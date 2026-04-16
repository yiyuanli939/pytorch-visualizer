<!--
  Track detail page: shows all tutorials in a track as a vertical timeline.
-->
<script lang="ts">
	import { page } from '$app/state';
	import { onMount } from 'svelte';
	import { apiUrl } from '$lib/api';
	import type { Track } from '$lib/types/catalog';

	let track = $state<Track | null>(null);
	let error = $state<string | null>(null);

	onMount(async () => {
		const trackId = page.params.track;
		try {
			const res = await fetch(apiUrl(`/catalog/tracks/${trackId}`));
			if (!res.ok) {
				error = `Track "${trackId}" not found`;
				return;
			}
			track = await res.json();
		} catch {
			error = 'Failed to load track';
		}
	});
</script>

<svelte:head>
	<title>{track?.title ?? 'Track'} — PyTorch Tutor</title>
</svelte:head>

<div class="flex-1 overflow-y-auto">
	{#if error}
		<div class="max-w-3xl mx-auto px-4 py-16 text-center">
			<p class="text-lg text-red-400 mb-4">{error}</p>
			<a href="/learn" class="text-[var(--color-accent)] hover:underline">Back to curriculum</a>
		</div>
	{:else if track}
		<section class="max-w-3xl mx-auto px-4 py-10">
			<a href="/learn" class="text-sm text-[var(--color-accent)] hover:underline mb-4 inline-block">
				Back to all tracks
			</a>
			<h1 class="text-3xl font-bold mb-2">{track.title}</h1>
			<p class="text-[var(--color-text-muted)] mb-8">{track.description}</p>

			<!-- Tutorial timeline -->
			<div class="space-y-0">
				{#each track.tutorials as tut, i}
					<div class="flex gap-4">
						<!-- Timeline connector -->
						<div class="flex flex-col items-center">
							<div
								class="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold shrink-0 {tut.status === 'implemented'
									? 'bg-[var(--color-success)]/20 text-[var(--color-success)] border-2 border-[var(--color-success)]'
									: 'bg-[var(--color-surface-hover)] text-[var(--color-text-muted)] border-2 border-[var(--color-border)]'}"
							>
								{i + 1}
							</div>
							{#if i < track.tutorials.length - 1}
								<div class="w-px flex-1 min-h-8 bg-[var(--color-border)]"></div>
							{/if}
						</div>

						<!-- Content -->
						<div class="pb-6 flex-1 min-w-0">
							{#if tut.status === 'implemented'}
								<a href="/tutorials/{tut.slug}" class="block p-4 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface)] hover:border-[var(--color-success)] transition-colors">
									<div class="flex items-center justify-between mb-1">
										<h3 class="font-semibold">{tut.title}</h3>
										<span class="text-xs text-[var(--color-text-muted)]">~{tut.estimated_minutes} min</span>
									</div>
									<p class="text-sm text-[var(--color-text-muted)]">{tut.description}</p>
									{#if tut.prerequisites.length > 0}
										<div class="mt-2 text-xs text-[var(--color-text-muted)]">
											Prerequisites: {tut.prerequisites.join(', ')}
										</div>
									{/if}
								</a>
							{:else}
								<div class="p-4 rounded-lg border border-dashed border-[var(--color-border)] opacity-60">
									<div class="flex items-center justify-between mb-1">
										<h3 class="font-semibold">{tut.title}</h3>
										<span class="text-xs px-2 py-0.5 rounded bg-[var(--color-surface-hover)]">coming soon</span>
									</div>
									<p class="text-sm text-[var(--color-text-muted)]">{tut.description}</p>
								</div>
							{/if}
						</div>
					</div>
				{/each}
			</div>
		</section>
	{:else}
		<div class="flex-1 flex items-center justify-center">
			<p class="text-[var(--color-text-muted)]">Loading track...</p>
		</div>
	{/if}
</div>
