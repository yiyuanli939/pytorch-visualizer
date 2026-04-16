<!--
  Computational Graph panel — visualizes the autograd DAG using D3.
  Nodes = tensor operations (grad_fn), edges = gradient flow paths.
  Forward direction shown in blue, highlighted node in accent color.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { traceStore } from '$lib/stores/trace.svelte';
	import type { ComputationalGraph, GraphNode, GraphEdge } from '$lib/types/trace';

	let svgContainer: HTMLDivElement;
	let svg: SVGSVGElement | null = null;

	const graph = $derived(traceStore.currentStep?.computational_graph ?? null);

	// Color map for node types
	const nodeColors: Record<string, string> = {
		operation: '#3b82f6',   // blue
		parameter: '#f97316',   // orange
		input: '#22c55e',       // green
		output: '#a78bfa',      // purple
	};

	function layoutGraph(g: ComputationalGraph): { nodes: (GraphNode & { x: number; y: number })[]; edges: GraphEdge[] } {
		// Simple layered layout: topological sort then assign layers
		const adjacency = new Map<string, string[]>();
		const inDegree = new Map<string, number>();

		for (const node of g.nodes) {
			adjacency.set(node.id, []);
			inDegree.set(node.id, 0);
		}
		for (const edge of g.edges) {
			adjacency.get(edge.source)?.push(edge.target);
			inDegree.set(edge.target, (inDegree.get(edge.target) ?? 0) + 1);
		}

		// Topological sort via Kahn's algorithm
		const queue: string[] = [];
		const layers = new Map<string, number>();

		for (const [id, deg] of inDegree) {
			if (deg === 0) {
				queue.push(id);
				layers.set(id, 0);
			}
		}

		while (queue.length > 0) {
			const current = queue.shift()!;
			const currentLayer = layers.get(current)!;
			for (const neighbor of adjacency.get(current) ?? []) {
				const newDeg = (inDegree.get(neighbor) ?? 1) - 1;
				inDegree.set(neighbor, newDeg);
				layers.set(neighbor, Math.max(layers.get(neighbor) ?? 0, currentLayer + 1));
				if (newDeg === 0) {
					queue.push(neighbor);
				}
			}
		}

		// Group nodes by layer
		const layerGroups = new Map<number, GraphNode[]>();
		for (const node of g.nodes) {
			const layer = layers.get(node.id) ?? 0;
			if (!layerGroups.has(layer)) layerGroups.set(layer, []);
			layerGroups.get(layer)!.push(node);
		}

		const LAYER_HEIGHT = 70;
		const NODE_WIDTH = 100;
		const maxLayers = Math.max(...layerGroups.keys(), 0) + 1;

		const positioned = g.nodes.map(node => {
			const layer = layers.get(node.id) ?? 0;
			const siblings = layerGroups.get(layer) ?? [node];
			const idx = siblings.indexOf(node);
			const totalWidth = siblings.length * NODE_WIDTH;

			return {
				...node,
				x: (idx + 0.5) * NODE_WIDTH - totalWidth / 2 + 250,
				y: layer * LAYER_HEIGHT + 40,
			};
		});

		return { nodes: positioned, edges: g.edges };
	}

	$effect(() => {
		if (!svgContainer || !graph) return;
		renderGraph(graph);
	});

	function renderGraph(g: ComputationalGraph) {
		const { nodes, edges } = layoutGraph(g);

		// Calculate SVG dimensions
		const maxX = Math.max(...nodes.map(n => n.x)) + 80;
		const maxY = Math.max(...nodes.map(n => n.y)) + 60;

		const nodeMap = new Map(nodes.map(n => [n.id, n]));

		// Build SVG manually for performance
		const svgNS = 'http://www.w3.org/2000/svg';

		// Clear previous
		svgContainer.innerHTML = '';

		const svgEl = document.createElementNS(svgNS, 'svg');
		svgEl.setAttribute('width', '100%');
		svgEl.setAttribute('height', '100%');
		svgEl.setAttribute('viewBox', `0 0 ${maxX} ${maxY}`);
		svgEl.style.minHeight = `${maxY}px`;

		// Draw edges
		for (const edge of edges) {
			const src = nodeMap.get(edge.source);
			const tgt = nodeMap.get(edge.target);
			if (!src || !tgt) continue;

			const line = document.createElementNS(svgNS, 'line');
			line.setAttribute('x1', String(src.x));
			line.setAttribute('y1', String(src.y + 14));
			line.setAttribute('x2', String(tgt.x));
			line.setAttribute('y2', String(tgt.y - 14));
			line.setAttribute('stroke', '#475569');
			line.setAttribute('stroke-width', '1.5');
			line.setAttribute('marker-end', 'url(#arrowhead)');
			svgEl.appendChild(line);
		}

		// Arrowhead marker
		const defs = document.createElementNS(svgNS, 'defs');
		const marker = document.createElementNS(svgNS, 'marker');
		marker.setAttribute('id', 'arrowhead');
		marker.setAttribute('viewBox', '0 0 10 10');
		marker.setAttribute('refX', '10');
		marker.setAttribute('refY', '5');
		marker.setAttribute('markerWidth', '6');
		marker.setAttribute('markerHeight', '6');
		marker.setAttribute('orient', 'auto');
		const path = document.createElementNS(svgNS, 'path');
		path.setAttribute('d', 'M 0 0 L 10 5 L 0 10 Z');
		path.setAttribute('fill', '#475569');
		marker.appendChild(path);
		defs.appendChild(marker);
		svgEl.insertBefore(defs, svgEl.firstChild);

		// Draw nodes
		for (const node of nodes) {
			const isHighlighted = node.id === g.highlighted_node;
			const color = nodeColors[node.node_type] ?? '#64748b';

			const group = document.createElementNS(svgNS, 'g');
			group.setAttribute('transform', `translate(${node.x}, ${node.y})`);

			// Node shape
			if (node.node_type === 'operation') {
				const rect = document.createElementNS(svgNS, 'rect');
				rect.setAttribute('x', '-40');
				rect.setAttribute('y', '-14');
				rect.setAttribute('width', '80');
				rect.setAttribute('height', '28');
				rect.setAttribute('rx', '4');
				rect.setAttribute('fill', isHighlighted ? color : '#1e293b');
				rect.setAttribute('stroke', color);
				rect.setAttribute('stroke-width', isHighlighted ? '2.5' : '1.5');
				group.appendChild(rect);
			} else {
				const circle = document.createElementNS(svgNS, 'ellipse');
				circle.setAttribute('rx', '40');
				circle.setAttribute('ry', '14');
				circle.setAttribute('fill', isHighlighted ? color : '#1e293b');
				circle.setAttribute('stroke', color);
				circle.setAttribute('stroke-width', isHighlighted ? '2.5' : '1.5');
				group.appendChild(circle);
			}

			// Label
			const label = node.label.replace(/Backward\d*$/, '').substring(0, 12);
			const text = document.createElementNS(svgNS, 'text');
			text.setAttribute('text-anchor', 'middle');
			text.setAttribute('dominant-baseline', 'central');
			text.setAttribute('fill', isHighlighted ? '#fff' : '#e2e8f0');
			text.setAttribute('font-size', '10');
			text.setAttribute('font-family', 'monospace');
			text.textContent = label;
			group.appendChild(text);

			svgEl.appendChild(group);
		}

		svgContainer.appendChild(svgEl);
	}
</script>

<div class="flex flex-col h-full overflow-hidden">
	<div class="px-3 py-2 border-b border-[var(--color-border)]">
		<span class="text-sm font-medium text-[var(--color-text-muted)]">Computational Graph</span>
	</div>

	<div class="flex-1 overflow-auto p-2" bind:this={svgContainer}>
		{#if !graph}
			<div class="text-sm text-[var(--color-text-muted)] italic p-3 space-y-1">
				{#if traceStore.totalSteps === 0}
					<p>The computational graph will appear here after you run code with gradient-tracked tensors.</p>
					<p class="text-xs">Use <code class="text-[var(--color-tensor)]">requires_grad=True</code> to enable tracking.</p>
				{:else}
					<p>No computational graph at this step.</p>
					<p class="text-xs">Graphs appear when tensors with requires_grad=True are involved in operations.</p>
				{/if}
			</div>
		{/if}
	</div>
</div>
