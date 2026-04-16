<script lang="ts">
	import '../app.css';
	import NavHeader from '$lib/components/NavHeader.svelte';
	import { onMount } from 'svelte';
	import { initKeyboardShortcuts } from '$lib/stores/keyboard.svelte';

	let { children } = $props();

	onMount(() => {
		const cleanup = initKeyboardShortcuts();
		return cleanup;
	});
</script>

<div class="h-screen flex flex-col bg-[var(--color-bg)] text-[var(--color-text)]">
	<NavHeader />
	{@render children()}
</div>
