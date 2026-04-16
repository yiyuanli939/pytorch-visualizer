<!--
  Learn page: curriculum map showing all 11 tracks and 75 tutorials.
  Implemented tutorials are clickable; planned ones show "Coming Soon".
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { apiUrl } from '$lib/api';
	import type { Track, CatalogStats } from '$lib/types/catalog';

	let tracks = $state<Track[]>([]);
	let stats = $state<CatalogStats | null>(null);
	let expandedTracks = $state<Set<string>>(new Set());

	onMount(async () => {
		const [tracksRes, statsRes] = await Promise.all([
			fetch(apiUrl('/catalog')),
			fetch(apiUrl('/catalog/stats')),
		]);
		tracks = await tracksRes.json();
		stats = await statsRes.json();
		// Expand the first track by default
		if (tracks.length > 0) {
			expandedTracks = new Set([tracks[0].id]);
		}
	});

	function toggleTrack(id: string) {
		const next = new Set(expandedTracks);
		if (next.has(id)) next.delete(id);
		else next.add(id);
		expandedTracks = next;
	}

	function trackProgress(track: Track): { implemented: number; total: number } {
		const implemented = track.tutorials.filter(t => t.status === 'implemented').length;
		return { implemented, total: track.tutorials.length };
	}
</script>

<svelte:head>
	<title>Learn — PyTorch Tutor</title>
</svelte:head>

<div class="flex-1 overflow-y-auto">
	<section class="max-w-4xl mx-auto px-4 py-10">
		<!-- Header -->
		<div class="mb-8">
			<h1 class="text-3xl font-bold mb-2">Learn Deep Learning</h1>
			<p class="text-[var(--color-text-muted)] mb-4">
				75 interactive tutorials across 11 tracks — from tensor basics to transformers, GANs, and diffusion models. Step through real PyTorch code and see what happens.
			</p>
			{#if stats}
				<div class="flex gap-4 text-sm">
					<span class="px-3 py-1 rounded bg-[var(--color-success)]/20 text-[var(--color-success)]">
						{stats.implemented} implemented
					</span>
					<span class="px-3 py-1 rounded bg-[var(--color-surface-hover)] text-[var(--color-text-muted)]">
						{stats.planned} coming soon
					</span>
					<span class="text-[var(--color-text-muted)]">
						{stats.total_tracks} tracks
					</span>
				</div>
			{/if}
		</div>

		<!-- Tracks -->
		<div class="space-y-3">
			{#each tracks as track}
				{@const progress = trackProgress(track)}
				<div class="rounded-lg border border-[var(--color-border)] bg-[var(--color-surface)] overflow-hidden">
					<!-- Track header -->
					<button
						onclick={() => toggleTrack(track.id)}
						class="w-full flex items-center justify-between px-5 py-4 hover:bg-[var(--color-surface-hover)] transition-colors cursor-pointer"
					>
						<div class="flex items-center gap-3 text-left">
							<span class="text-xs text-[var(--color-text-muted)]">
								{expandedTracks.has(track.id) ? '\u25BC' : '\u25B6'}
							</span>
							<div>
								<h2 class="text-lg font-semibold">{track.title}</h2>
								<p class="text-xs text-[var(--color-text-muted)]">{track.description}</p>
							</div>
						</div>
						<div class="flex items-center gap-3">
							<span class="text-xs text-[var(--color-text-muted)]">
								{progress.implemented}/{progress.total} ready
							</span>
							<!-- Progress bar -->
							<div class="w-24 h-1.5 rounded-full bg-[var(--color-surface-hover)]">
								<div
									class="h-full rounded-full bg-[var(--color-success)] transition-all"
									style="width: {progress.total > 0 ? (progress.implemented / progress.total) * 100 : 0}%"
								></div>
							</div>
						</div>
					</button>

					<!-- Tutorial list -->
					{#if expandedTracks.has(track.id)}
						<div class="border-t border-[var(--color-border)] px-5 py-3 space-y-1">
							{#each track.tutorials as tut, i}
								{#if tut.status === 'implemented'}
									<a
										href="/tutorials/{tut.slug}"
										class="flex items-center gap-3 px-3 py-2 rounded hover:bg-[var(--color-surface-hover)] transition-colors"
									>
										<span class="w-6 h-6 flex items-center justify-center rounded-full bg-[var(--color-success)]/20 text-[var(--color-success)] text-xs font-bold">
											{i + 1}
										</span>
										<div class="flex-1 min-w-0">
											<span class="text-sm font-medium">{tut.title}</span>
											<span class="text-xs text-[var(--color-text-muted)] ml-2">{tut.estimated_minutes} min</span>
										</div>
										<span class="text-xs text-[var(--color-text-muted)]">{tut.source}</span>
									</a>
								{:else}
									<div class="flex items-center gap-3 px-3 py-2 opacity-50">
										<span class="w-6 h-6 flex items-center justify-center rounded-full bg-[var(--color-surface-hover)] text-[var(--color-text-muted)] text-xs">
											{i + 1}
										</span>
										<div class="flex-1 min-w-0">
											<span class="text-sm">{tut.title}</span>
											<span class="text-xs text-[var(--color-text-muted)] ml-2">{tut.estimated_minutes} min</span>
										</div>
										<span class="text-xs px-2 py-0.5 rounded bg-[var(--color-surface-hover)] text-[var(--color-text-muted)]">
											coming soon
										</span>
									</div>
								{/if}
							{/each}
						</div>
					{/if}
				</div>
			{/each}
		</div>
	</section>
</div>
