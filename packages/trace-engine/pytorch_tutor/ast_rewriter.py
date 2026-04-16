"""AST transformation to insert tracing calls after every statement.

This is the core mechanism that makes "step through your PyTorch code" work.
Similar to Python Tutor's use of bdb, but we rewrite the AST to inject
capture calls rather than using the debugger protocol. This gives us more
control over what state we capture at each step.
"""

from __future__ import annotations

import ast
import textwrap


TRACER_VAR = "__pt_tracer__"


class TraceInserter(ast.NodeTransformer):
    """Inserts a tracer checkpoint call after every statement.

    Transforms:
        x = torch.randn(3, 4)
        y = x @ x.T

    Into:
        x = torch.randn(3, 4)
        __pt_tracer__._checkpoint(1, locals(), "x = torch.randn(3, 4)")
        y = x @ x.T
        __pt_tracer__._checkpoint(2, locals(), "y = x @ x.T")
    """

    def _make_checkpoint(self, lineno: int, code_text: str) -> ast.Expr:
        """Create an AST node for: __pt_tracer__._checkpoint(lineno, locals(), code_text)"""
        call = ast.Call(
            func=ast.Attribute(
                value=ast.Name(id=TRACER_VAR, ctx=ast.Load()),
                attr="_checkpoint",
                ctx=ast.Load(),
            ),
            args=[
                ast.Constant(value=lineno),
                ast.Call(
                    func=ast.Name(id="locals", ctx=ast.Load()),
                    args=[],
                    keywords=[],
                ),
                ast.Constant(value=code_text),
            ],
            keywords=[],
        )
        expr = ast.Expr(value=call)
        ast.copy_location(expr, ast.Constant(value=None, lineno=lineno, col_offset=0))
        ast.fix_missing_locations(expr)
        return expr

    def _get_source_text(self, node: ast.AST) -> str:
        """Get the source text for a node, falling back to ast.unparse."""
        try:
            return ast.unparse(node)
        except Exception:
            return f"<line {getattr(node, 'lineno', '?')}>"

    def _instrument_body(self, body: list[ast.stmt]) -> list[ast.stmt]:
        """Insert checkpoint calls after each statement in a body."""
        new_body: list[ast.stmt] = []
        for stmt in body:
            # First, recursively transform the statement
            stmt = self.visit(stmt)
            new_body.append(stmt)

            # Then insert a checkpoint after it (but not after control-flow-only stmts)
            if not isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                lineno = getattr(stmt, "lineno", 0)
                code_text = self._get_source_text(stmt)
                new_body.append(self._make_checkpoint(lineno, code_text))

        return new_body

    def visit_Module(self, node: ast.Module) -> ast.Module:
        node.body = self._instrument_body(node.body)
        return node

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.FunctionDef:
        node.body = self._instrument_body(node.body)
        return node

    def visit_AsyncFunctionDef(
        self, node: ast.AsyncFunctionDef
    ) -> ast.AsyncFunctionDef:
        node.body = self._instrument_body(node.body)
        return node

    def visit_For(self, node: ast.For) -> ast.For:
        node.body = self._instrument_body(node.body)
        if node.orelse:
            node.orelse = self._instrument_body(node.orelse)
        return node

    def visit_While(self, node: ast.While) -> ast.While:
        node.body = self._instrument_body(node.body)
        if node.orelse:
            node.orelse = self._instrument_body(node.orelse)
        return node

    def visit_If(self, node: ast.If) -> ast.If:
        node.body = self._instrument_body(node.body)
        if node.orelse:
            node.orelse = self._instrument_body(node.orelse)
        return node

    def visit_With(self, node: ast.With) -> ast.With:
        node.body = self._instrument_body(node.body)
        return node

    def visit_Try(self, node: ast.Try) -> ast.Try:
        node.body = self._instrument_body(node.body)
        for handler in node.handlers:
            handler.body = self._instrument_body(handler.body)
        if node.orelse:
            node.orelse = self._instrument_body(node.orelse)
        if node.finalbody:
            node.finalbody = self._instrument_body(node.finalbody)
        return node


def rewrite(source: str) -> str:
    """Parse Python source, insert tracing checkpoints, return modified source.

    The returned source expects a `__pt_tracer__` variable in the execution
    namespace that has a `_checkpoint(line, locals_dict, code_text)` method.
    """
    source = textwrap.dedent(source)
    tree = ast.parse(source)
    transformer = TraceInserter()
    new_tree = transformer.visit(tree)
    ast.fix_missing_locations(new_tree)
    return ast.unparse(new_tree)
