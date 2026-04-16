<!--
  Landing page: hero, example cards, tutorial cards.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { apiUrl } from '$lib/api';
	import type { ExampleSummary, TutorialSummary } from '$lib/types/tutorial';

	let examples = $state<ExampleSummary[]>([]);
	let tutorials = $state<TutorialSummary[]>([]);

	const categoryLabels: Record<string, string> = {
		fundamentals: 'Fundamentals',
		'neural-networks': 'Neural Networks',
		training: 'Training',
		advanced: 'Advanced',
	};

	const categoryOrder = ['fundamentals', 'neural-networks', 'training', 'advanced'];

	const grouped = $derived(() => {
		const groups: Record<string, ExampleSummary[]> = {};
		for (const ex of examples) {
			if (!groups[ex.category]) groups[ex.category] = [];
			groups[ex.category].push(ex);
		}
		return groups;
	});

	onMount(async () => {
		const [exRes, tutRes] = await Promise.all([
			fetch(apiUrl('/examples')),
			fetch(apiUrl('/tutorials')),
		]);
		examples = await exRes.json();
		tutorials = await tutRes.json();
	});
</script>

<svelte:head>
	<title>PyTorch Tutor — Step Through Deep Learning Code</title>
</svelte:head>

<div class="flex-1 overflow-y-auto">
	<!-- Hero -->
	<section class="text-center py-16 px-4">
		<h1 class="text-4xl font-bold mb-3">
			Step Through <span class="text-[var(--color-accent)]">PyTorch</span> Code
		</h1>
		<p class="text-lg text-[var(--color-text-muted)] max-w-2xl mx-auto mb-6">
			Write deep learning code and visualize what happens at every line — tensor shapes, computational graphs, gradients, and more. Like Python Tutor, but for PyTorch.
		</p>
		<a
			href="/playground"
			class="inline-block px-6 py-3 text-lg font-semibold rounded-lg bg-[var(--color-accent)] hover:bg-[var(--color-accent-hover)] transition-colors"
		>
			Start Coding
		</a>
	</section>

	<!-- Examples -->
	<section class="max-w-5xl mx-auto px-4 pb-12">
		<h2 class="text-2xl font-bold mb-6">Examples</h2>
		{#each categoryOrder as cat}
			{@const items = grouped()[cat]}
			{#if items && items.length > 0}
				<h3 class="text-sm font-semibold text-[var(--color-text-muted)] uppercase tracking-wider mt-6 mb-3">
					{categoryLabels[cat] ?? cat}
				</h3>
				<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
					{#each items as ex}
						<a
							href="/playground?example={ex.slug}"
							class="block p-4 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface)] hover:border-[var(--color-accent)] hover:bg-[var(--color-surface-hover)] transition-colors"
						>
							<div class="font-medium mb-1">{ex.title}</div>
							<div class="text-xs text-[var(--color-text-muted)]">{ex.description}</div>
						</a>
					{/each}
				</div>
			{/if}
		{/each}
	</section>

	<!-- Tutorials -->
	{#if tutorials.length > 0}
		<section class="max-w-5xl mx-auto px-4 pb-16">
			<h2 class="text-2xl font-bold mb-6">Tutorials</h2>
			<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
				{#each tutorials as tut}
					<a
						href="/tutorials/{tut.slug}"
						class="block p-4 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface)] hover:border-[var(--color-accent)] hover:bg-[var(--color-surface-hover)] transition-colors"
					>
						<div class="font-medium mb-1">{tut.title}</div>
						<div class="text-xs text-[var(--color-text-muted)] mb-2">{tut.description}</div>
						<div class="flex items-center gap-2 text-xs text-[var(--color-text-muted)]">
							<span>~{tut.estimated_minutes} min</span>
							{#if tut.prerequisites.length > 0}
								<span class="px-1.5 py-0.5 rounded bg-[var(--color-surface-hover)]">
									Requires: {tut.prerequisites.join(', ')}
								</span>
							{/if}
						</div>
					</a>
				{/each}
			</div>
		</section>
	{/if}
</div>
