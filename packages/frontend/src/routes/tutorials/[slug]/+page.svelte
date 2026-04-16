<!--
  Tutorial viewer: visualizer + tutorial annotation panel.
  Auto-runs the tutorial code on load.
-->
<script lang="ts">
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { apiUrl } from '$lib/api';
	import CodeEditor from '$lib/components/CodeEditor.svelte';
	import StepControls from '$lib/components/StepControls.svelte';
	import TensorInspector from '$lib/components/TensorInspector.svelte';
	import CompGraph from '$lib/components/CompGraph.svelte';
	import TutorialPanel from '$lib/components/TutorialPanel.svelte';
	import { traceStore } from '$lib/stores/trace.svelte';
	import type { Tutorial } from '$lib/types/tutorial';

	let tutorial = $state<Tutorial | null>(null);
	let error = $state<string | null>(null);

	onMount(async () => {
		const slug = page.params.slug;
		try {
			const res = await fetch(apiUrl(`/tutorials/${slug}`));
			if (!res.ok) {
				error = `Tutorial "${slug}" not found`;
				return;
			}
			tutorial = await res.json();
		} catch (e) {
			error = 'Failed to load tutorial';
		}
	});
</script>

<svelte:head>
	<title>{tutorial?.title ?? 'Tutorial'} — PyTorch Tutor</title>
</svelte:head>

{#if error}
	<div class="flex-1 flex items-center justify-center">
		<div class="text-center">
			<p class="text-lg text-red-400 mb-4">{error}</p>
			<a href="/tutorials" class="text-[var(--color-accent)] hover:underline">Back to tutorials</a>
		</div>
	</div>
{:else if tutorial}
	<div class="flex-1 flex min-h-0">
		<!-- Left: Code Editor (narrower) -->
		<div class="w-[35%] border-r border-[var(--color-border)] flex flex-col min-h-0">
			<CodeEditor initialCode={tutorial.code} showExamples={false} autoRun={true} />
		</div>

		<!-- Center: Visualization panels -->
		<div class="w-[35%] flex flex-col min-h-0 border-r border-[var(--color-border)]">
			<div class="flex-1 min-h-0 border-b border-[var(--color-border)]">
				<TensorInspector />
			</div>
			<div class="flex-1 min-h-0">
				<CompGraph />
			</div>
		</div>

		<!-- Right: Tutorial panel -->
		<div class="w-[30%] flex flex-col min-h-0">
			<TutorialPanel
				annotations={tutorial.annotations}
				keyConcepts={tutorial.key_concepts}
				sourceDetails={tutorial.source_details}
			/>
		</div>
	</div>

	<StepControls />
{:else}
	<div class="flex-1 flex items-center justify-center">
		<p class="text-[var(--color-text-muted)]">Loading tutorial...</p>
	</div>
{/if}
