<!--
  Tensor Inspector panel — shows tensor shapes, dtypes, values, and histograms
  for the current step. This is the PyTorch equivalent of Python Tutor's
  variable inspector.
-->
<script lang="ts">
	import { traceStore } from '$lib/stores/trace.svelte';
	import type { TensorState } from '$lib/types/trace';

	const tensors = $derived(traceStore.currentStep?.tensor_states ?? []);
	const pythonVars = $derived(traceStore.currentStep?.python_state?.globals ?? {});

	let expandedTensors = $state<Set<string>>(new Set());

	function toggleExpand(name: string) {
		const next = new Set(expandedTensors);
		if (next.has(name)) {
			next.delete(name);
		} else {
			next.add(name);
		}
		expandedTensors = next;
	}

	function formatShape(shape: number[]): string {
		return `(${shape.join(', ')})`;
	}

	function formatStat(val: number | null): string {
		if (val === null) return '-';
		return val.toFixed(4);
	}

	function gradBadge(t: TensorState): string {
		if (t.grad_fn) return t.grad_fn;
		if (t.requires_grad) return 'leaf';
		return '';
	}

	function histMax(histogram: number[]): number {
		return Math.max(...histogram);
	}

	function barHeight(bin: number, max: number): string {
		return max > 0 ? `${(bin / max) * 100}%` : '0%';
	}
</script>

<div class="flex flex-col h-full overflow-hidden">
	<div class="px-3 py-2 border-b border-[var(--color-border)]">
		<span class="text-sm font-medium text-[var(--color-text-muted)]">Tensor Inspector</span>
	</div>

	<div class="flex-1 overflow-y-auto p-3 space-y-2">
		{#if traceStore.totalSteps === 0}
			<div class="text-sm text-[var(--color-text-muted)] italic space-y-2">
				<p>Write PyTorch code and click <strong>Visualize</strong> to see tensor state here.</p>
				<p>Try loading an example from the <strong>Examples</strong> dropdown in the code editor.</p>
				<p class="text-xs">Keyboard: Arrow keys to step, Space to play/pause</p>
			</div>
		{:else if tensors.length === 0}
			<p class="text-sm text-[var(--color-text-muted)] italic">No tensors in scope at this step.</p>
		{/if}

		{#each tensors as tensor (tensor.name)}
			<div class="rounded border border-[var(--color-border)] bg-[var(--color-surface)]">
				<!-- Header row -->
				<button
					onclick={() => toggleExpand(tensor.name)}
					class="w-full flex items-center gap-2 px-3 py-2 text-left hover:bg-[var(--color-surface-hover)] transition-colors cursor-pointer"
				>
					<span class="text-xs text-[var(--color-text-muted)]">
						{expandedTensors.has(tensor.name) ? '\u25BC' : '\u25B6'}
					</span>
					<span class="font-mono text-sm font-semibold text-[var(--color-tensor)]">
						{tensor.name}
					</span>
					<span class="text-xs px-1.5 py-0.5 rounded bg-blue-900/40 text-blue-300">
						{formatShape(tensor.shape)}
					</span>
					<span class="text-xs text-[var(--color-text-muted)]">
						{tensor.dtype}
					</span>
					{#if gradBadge(tensor)}
						<span class="text-xs px-1.5 py-0.5 rounded bg-orange-900/40 text-[var(--color-grad)]">
							{gradBadge(tensor)}
						</span>
					{/if}
				</button>

				<!-- Expanded details -->
				{#if expandedTensors.has(tensor.name)}
					<div class="px-3 pb-3 space-y-2 border-t border-[var(--color-border)]">
						<!-- Stats -->
						<div class="grid grid-cols-4 gap-2 pt-2">
							<div class="stat-box">
								<span class="stat-label">min</span>
								<span class="stat-value">{formatStat(tensor.min)}</span>
							</div>
							<div class="stat-box">
								<span class="stat-label">max</span>
								<span class="stat-value">{formatStat(tensor.max)}</span>
							</div>
							<div class="stat-box">
								<span class="stat-label">mean</span>
								<span class="stat-value">{formatStat(tensor.mean)}</span>
							</div>
							<div class="stat-box">
								<span class="stat-label">std</span>
								<span class="stat-value">{formatStat(tensor.std)}</span>
							</div>
						</div>

						<!-- Histogram -->
						{#if tensor.histogram}
							<div>
								<span class="text-xs text-[var(--color-text-muted)]">Distribution</span>
								<div class="flex items-end gap-px h-12 mt-1">
									{#each tensor.histogram as bin}
										<div
											class="flex-1 bg-[var(--color-tensor)] rounded-t opacity-70"
											style="height: {barHeight(bin, histMax(tensor.histogram!))}"
										></div>
									{/each}
								</div>
							</div>
						{/if}

						<!-- Values (small tensors) -->
						{#if tensor.values !== null}
							<div>
								<span class="text-xs text-[var(--color-text-muted)]">Values</span>
								<pre class="text-xs mt-1 p-2 rounded bg-[var(--color-bg)] overflow-x-auto">{JSON.stringify(tensor.values, null, 2)}</pre>
							</div>
						{/if}

						<!-- Metadata -->
						<div class="text-xs text-[var(--color-text-muted)] space-y-0.5">
							<div>device: {tensor.device}</div>
							<div>requires_grad: {tensor.requires_grad}</div>
							{#if tensor.grad_fn}
								<div>grad_fn: <span class="text-[var(--color-grad)]">{tensor.grad_fn}</span></div>
							{/if}
						</div>
					</div>
				{/if}
			</div>
		{/each}

		<!-- Non-tensor variables -->
		{#if Object.keys(pythonVars).length > 0}
			<div class="mt-4 pt-3 border-t border-[var(--color-border)]">
				<span class="text-xs font-medium text-[var(--color-text-muted)]">Python Variables</span>
				<div class="mt-1 space-y-1">
					{#each Object.entries(pythonVars) as [name, value]}
						{#if !tensors.some(t => t.name === name)}
							<div class="flex gap-2 text-xs">
								<span class="font-mono text-[var(--color-success)]">{name}</span>
								<span class="text-[var(--color-text-muted)] truncate">{value}</span>
							</div>
						{/if}
					{/each}
				</div>
			</div>
		{/if}
	</div>
</div>

<style>
	.stat-box {
		display: flex;
		flex-direction: column;
		align-items: center;
		padding: 4px;
		border-radius: 4px;
		background: var(--color-bg);
	}
	.stat-label {
		font-size: 10px;
		color: var(--color-text-muted);
	}
	.stat-value {
		font-size: 12px;
		font-family: monospace;
		color: var(--color-text);
	}
</style>
