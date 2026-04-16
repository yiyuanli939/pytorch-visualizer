<!--
  Playground: the main visualizer.
  Supports ?example={slug} URL param to pre-load example code.
-->
<script lang="ts">
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { apiUrl } from '$lib/api';
	import CodeEditor from '$lib/components/CodeEditor.svelte';
	import StepControls from '$lib/components/StepControls.svelte';
	import TensorInspector from '$lib/components/TensorInspector.svelte';
	import CompGraph from '$lib/components/CompGraph.svelte';
	import { traceStore } from '$lib/stores/trace.svelte';
	import type { Example } from '$lib/types/tutorial';

	let initialCode = $state('');
	let loaded = $state(false);

	onMount(async () => {
		const exampleSlug = page.url.searchParams.get('example');
		if (exampleSlug) {
			try {
				const res = await fetch(apiUrl(`/examples/${exampleSlug}`));
				if (res.ok) {
					const data: Example = await res.json();
					initialCode = data.code;
				}
			} catch {
				// Fall through to default code
			}
		}
		loaded = true;
	});
</script>

<svelte:head>
	<title>Playground — PyTorch Tutor</title>
</svelte:head>

{#if loaded}
	<!-- Main content: two-column layout -->
	<div class="flex-1 flex min-h-0">
		<!-- Left: Code Editor -->
		<div class="w-1/2 border-r border-[var(--color-border)] flex flex-col min-h-0">
			<CodeEditor {initialCode} />
		</div>

		<!-- Right: Visualization panels (stacked) -->
		<div class="w-1/2 flex flex-col min-h-0">
			<div class="flex-1 min-h-0 border-b border-[var(--color-border)]">
				<TensorInspector />
			</div>
			<div class="flex-1 min-h-0">
				<CompGraph />
			</div>
		</div>
	</div>

	<!-- Bottom: Step Controls -->
	<StepControls />

	<!-- Stdout output -->
	{#if traceStore.trace?.stdout}
		<div class="px-4 py-2 bg-[var(--color-bg)] border-t border-[var(--color-border)] shrink-0">
			<span class="text-xs text-[var(--color-text-muted)]">stdout:</span>
			<pre class="text-xs text-[var(--color-success)] mt-1">{traceStore.trace.stdout}</pre>
		</div>
	{/if}
{/if}
