<!--
  Tutorial annotation panel — shows the explanation for the current step range.
  Syncs with the trace step index to display contextual explanations.
-->
<script lang="ts">
	import { traceStore } from '$lib/stores/trace.svelte';
	import type { TutorialSourceDetails, TutorialStepAnnotation } from '$lib/types/tutorial';

	let {
		annotations,
		keyConcepts = [],
		sourceDetails = null
	}: {
		annotations: TutorialStepAnnotation[];
		keyConcepts?: string[];
		sourceDetails?: TutorialSourceDetails | null;
	} = $props();

	const currentAnnotationIndex = $derived(() => {
		const stepIdx = traceStore.currentStepIndex;
		return annotations.findIndex(
			(a) => stepIdx >= a.step_range[0] && stepIdx <= a.step_range[1]
		);
	});

	const currentAnnotation = $derived(() => {
		const idx = currentAnnotationIndex();
		return idx >= 0 ? annotations[idx] : null;
	});

	function goToSection(index: number) {
		if (index >= 0 && index < annotations.length) {
			traceStore.goToStep(annotations[index].step_range[0]);
		}
	}

	function prevSection() {
		const idx = currentAnnotationIndex();
		if (idx > 0) goToSection(idx - 1);
	}

	function nextSection() {
		const idx = currentAnnotationIndex();
		if (idx < annotations.length - 1) goToSection(idx + 1);
	}
</script>

<div class="flex flex-col h-full overflow-hidden">
	<div class="flex items-center justify-between px-3 py-2 border-b border-[var(--color-border)]">
		<span class="text-sm font-medium text-[var(--color-text-muted)]">Tutorial Guide</span>
		{#if currentAnnotationIndex() >= 0}
			<span class="text-xs text-[var(--color-text-muted)]">
				Section {currentAnnotationIndex() + 1} of {annotations.length}
			</span>
		{/if}
	</div>

	<div class="flex-1 overflow-y-auto p-4">
		{#if currentAnnotation()}
			<h3 class="text-base font-semibold text-[var(--color-accent)] mb-2">
				{currentAnnotation()!.title}
			</h3>
			{#if sourceDetails}
				<div class="mb-3 text-xs text-[var(--color-text-muted)] space-y-1">
					<div>
						<a
							href={sourceDetails.url}
							target="_blank"
							rel="noreferrer"
							class="text-[var(--color-accent)] hover:underline"
						>
							Source: {sourceDetails.label}
						</a>
					</div>
					{#if sourceDetails.paper_title}
						<div>
							{#if sourceDetails.paper_url}
								<a
									href={sourceDetails.paper_url}
									target="_blank"
									rel="noreferrer"
									class="hover:underline"
								>
									{sourceDetails.paper_title}
								</a>
							{:else}
								{sourceDetails.paper_title}
							{/if}
						</div>
					{/if}
				</div>
			{/if}
			<p class="text-sm leading-relaxed text-[var(--color-text)]">
				{currentAnnotation()!.explanation}
			</p>
			{#if keyConcepts.length > 0}
				<div class="mt-4">
					<p class="text-xs font-medium uppercase tracking-wide text-[var(--color-text-muted)] mb-2">
						Key Ideas
					</p>
					<ul class="space-y-2 text-sm text-[var(--color-text)]">
						{#each keyConcepts as concept}
							<li>{concept}</li>
						{/each}
					</ul>
				</div>
			{/if}
		{:else if traceStore.totalSteps === 0}
			<p class="text-sm text-[var(--color-text-muted)] italic">
				Click "Visualize" to start the tutorial. Then use the step controls to walk through each section.
			</p>
		{:else}
			<p class="text-sm text-[var(--color-text-muted)] italic">
				Use the step controls or the section buttons below to navigate.
			</p>
		{/if}
	</div>

	<!-- Section navigation -->
	<div class="border-t border-[var(--color-border)] px-3 py-3 space-y-3">
		<div class="space-y-1">
			{#each annotations as annotation, i}
				<button
					onclick={() => goToSection(i)}
					class="w-full text-left px-2 py-1 rounded text-xs transition-colors cursor-pointer {currentAnnotationIndex() === i
						? 'bg-[var(--color-surface-hover)] text-[var(--color-accent)]'
						: 'text-[var(--color-text-muted)] hover:bg-[var(--color-surface-hover)] hover:text-[var(--color-text)]'}"
				>
					{i + 1}. {annotation.title}
				</button>
			{/each}
		</div>
		<div class="flex items-center justify-between">
		<button
			onclick={prevSection}
			disabled={currentAnnotationIndex() <= 0}
			class="px-3 py-1 text-xs rounded bg-[var(--color-surface-hover)] hover:bg-[var(--color-accent)] disabled:opacity-30 transition-colors cursor-pointer"
		>
			Prev Section
		</button>
		<div class="flex gap-1">
			{#each annotations as _, i}
				<button
					onclick={() => goToSection(i)}
					class="w-2 h-2 rounded-full transition-colors cursor-pointer {currentAnnotationIndex() === i
						? 'bg-[var(--color-accent)]'
						: 'bg-[var(--color-surface-hover)]'}"
					aria-label="Go to section {i + 1}"
				></button>
			{/each}
		</div>
		<button
			onclick={nextSection}
			disabled={currentAnnotationIndex() >= annotations.length - 1}
			class="px-3 py-1 text-xs rounded bg-[var(--color-surface-hover)] hover:bg-[var(--color-accent)] disabled:opacity-30 transition-colors cursor-pointer"
		>
			Next Section
		</button>
		</div>
	</div>
</div>
