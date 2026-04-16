<!--
  Tutorial listing page.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { apiUrl } from '$lib/api';
	import type { TutorialSummary } from '$lib/types/tutorial';

	let tutorials = $state<TutorialSummary[]>([]);

	onMount(async () => {
		const res = await fetch(apiUrl('/tutorials'));
		tutorials = await res.json();
	});
</script>

<svelte:head>
	<title>Tutorials — PyTorch Tutor</title>
</svelte:head>

<div class="flex-1 overflow-y-auto">
	<section class="max-w-3xl mx-auto px-4 py-12">
		<h1 class="text-3xl font-bold mb-2">Tutorials</h1>
		<p class="text-[var(--color-text-muted)] mb-8">
			Guided walkthroughs that explain deep learning concepts step-by-step as you watch the code execute.
		</p>

		{#if tutorials.length === 0}
			<p class="text-[var(--color-text-muted)]">Loading tutorials...</p>
		{:else}
			<div class="space-y-4">
				{#each tutorials as tut, i}
					<a
						href="/tutorials/{tut.slug}"
						class="block p-5 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface)] hover:border-[var(--color-accent)] hover:bg-[var(--color-surface-hover)] transition-colors"
					>
						<div class="flex items-start justify-between">
							<div>
								<div class="flex items-center gap-2 mb-1">
									<span class="text-xs px-2 py-0.5 rounded bg-[var(--color-accent)]/20 text-[var(--color-accent)]">
										{i + 1}
									</span>
									<h2 class="text-lg font-semibold">{tut.title}</h2>
								</div>
								<p class="text-sm text-[var(--color-text-muted)]">{tut.description}</p>
							</div>
							<span class="text-xs text-[var(--color-text-muted)] whitespace-nowrap">
								~{tut.estimated_minutes} min
							</span>
						</div>
						{#if tut.prerequisites.length > 0}
							<div class="mt-2 text-xs text-[var(--color-text-muted)]">
								Prerequisites: {tut.prerequisites.join(', ')}
							</div>
						{/if}
					</a>
				{/each}
			</div>
		{/if}
	</section>
</div>
