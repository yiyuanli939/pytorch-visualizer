<!--
  Monaco-based code editor with line highlighting for the current step.
  Supports ExamplePicker for loading examples and an initialCode prop for tutorials.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { traceStore } from '$lib/stores/trace.svelte';
	import ExamplePicker from '$lib/components/ExamplePicker.svelte';

	let {
		initialCode = '',
		readonly = false,
		showExamples = true,
		autoRun = false,
	}: {
		initialCode?: string;
		readonly?: boolean;
		showExamples?: boolean;
		autoRun?: boolean;
	} = $props();

	let editorContainer: HTMLDivElement;
	let editor: any;
	let decorations: string[] = [];

	const DEFAULT_CODE = `import torch

# Create tensors and observe their shapes
x = torch.randn(3, 4)
y = x @ x.T
z = y.sum()

# Enable gradients and watch the computational graph
a = torch.tensor([2.0, 3.0], requires_grad=True)
b = a * 3
c = b ** 2
loss = c.sum()
loss.backward()
grad = a.grad
`;

	// eslint-disable-next-line -- intentionally read once at init, not reactively
	let code = $state(initialCode || DEFAULT_CODE);

	onMount(async () => {
		const loader = await import('@monaco-editor/loader');
		const monaco = await loader.default.init();

		editor = monaco.editor.create(editorContainer, {
			value: code,
			language: 'python',
			theme: 'vs-dark',
			minimap: { enabled: false },
			fontSize: 14,
			lineNumbers: 'on',
			scrollBeyondLastLine: false,
			automaticLayout: true,
			padding: { top: 12 },
			readOnly: readonly,
		});

		editor.onDidChangeModelContent(() => {
			code = editor.getValue();
		});

		if (autoRun && code) {
			traceStore.executeCode(code);
		}
	});

	// Highlight the current line when step changes
	$effect(() => {
		const step = traceStore.currentStep;
		if (!editor || !step) return;

		const lineNum = step.line_number;
		if (lineNum <= 0) return;

		decorations = editor.deltaDecorations(decorations, [
			{
				range: { startLineNumber: lineNum, startColumn: 1, endLineNumber: lineNum, endColumn: 1 },
				options: {
					isWholeLine: true,
					className: 'current-line-highlight',
					glyphMarginClassName: 'current-line-glyph',
				},
			},
		]);

		editor.revealLineInCenter(lineNum);
	});

	function handleRun() {
		traceStore.executeCode(code);
	}

	function loadCode(newCode: string) {
		code = newCode;
		if (editor) {
			editor.setValue(newCode);
		}
	}
</script>

<div class="flex flex-col h-full">
	<div class="flex items-center justify-between gap-2 px-3 py-2 border-b border-[var(--color-border)]">
		<div class="flex items-center gap-2">
			<span class="text-sm font-medium text-[var(--color-text-muted)]">Code</span>
			{#if showExamples}
				<ExamplePicker onSelect={loadCode} />
			{/if}
		</div>
		<button
			onclick={handleRun}
			disabled={traceStore.isLoading}
			class="px-4 py-1.5 text-sm font-medium rounded bg-[var(--color-accent)] hover:bg-[var(--color-accent-hover)] disabled:opacity-50 transition-colors cursor-pointer"
		>
			{traceStore.isLoading ? 'Running...' : 'Visualize'}
		</button>
	</div>
	<div bind:this={editorContainer} class="flex-1 min-h-0"></div>
</div>

<style>
	:global(.current-line-highlight) {
		background-color: rgba(59, 130, 246, 0.15) !important;
		border-left: 3px solid var(--color-accent) !important;
	}
	:global(.current-line-glyph) {
		background-color: var(--color-accent);
		width: 3px !important;
		margin-left: 3px;
	}
</style>
