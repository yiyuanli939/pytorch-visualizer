<!--
  Navigation header — shown on all pages.
  Brand + nav links + optional step indicator.
-->
<script lang="ts">
	import { page } from '$app/state';
	import { traceStore } from '$lib/stores/trace.svelte';

	const navLinks = [
		{ href: '/', label: 'Home' },
		{ href: '/playground', label: 'Playground' },
		{ href: '/learn', label: 'Learn' },
		{ href: '/tutorials', label: 'Tutorials' },
	];

	function isActive(href: string): boolean {
		if (href === '/') return page.url.pathname === '/';
		return page.url.pathname.startsWith(href);
	}

	const showSteps = $derived(
		(page.url.pathname.startsWith('/playground') || page.url.pathname.startsWith('/tutorials/')) &&
		traceStore.totalSteps > 0
	);
</script>

<header class="flex items-center justify-between px-4 py-2 border-b border-[var(--color-border)] bg-[var(--color-surface)] shrink-0">
	<div class="flex items-center gap-6">
		<a href="/" class="text-lg font-bold hover:opacity-80 transition-opacity">
			<span class="text-[var(--color-accent)]">PyTorch</span> Tutor
		</a>
		<nav class="flex items-center gap-1">
			{#each navLinks as link}
				<a
					href={link.href}
					class="px-3 py-1 text-sm rounded transition-colors {isActive(link.href)
						? 'bg-[var(--color-accent)] text-white'
						: 'text-[var(--color-text-muted)] hover:text-[var(--color-text)] hover:bg-[var(--color-surface-hover)]'}"
				>
					{link.label}
				</a>
			{/each}
		</nav>
	</div>

	{#if showSteps}
		<span class="text-xs text-[var(--color-text-muted)]">
			{traceStore.totalSteps} steps captured
		</span>
	{/if}
</header>
