<!--
  Dropdown to browse and load example code into the editor.
  Fetches examples from the API and groups them by category.
-->
<script lang="ts">
	import { apiUrl } from '$lib/api';
	import type { ExampleSummary, Example } from '$lib/types/tutorial';

	let { onSelect }: { onSelect: (code: string) => void } = $props();

	let isOpen = $state(false);
	let examples = $state<ExampleSummary[]>([]);
	let loading = $state(false);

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

	async function fetchExamples() {
		if (examples.length > 0) return;
		loading = true;
		try {
			const res = await fetch(apiUrl('/examples'));
			examples = await res.json();
		} finally {
			loading = false;
		}
	}

	async function selectExample(slug: string) {
		const res = await fetch(apiUrl(`/examples/${slug}`));
		const data: Example = await res.json();
		onSelect(data.code);
		isOpen = false;
	}

	function toggle() {
		isOpen = !isOpen;
		if (isOpen) fetchExamples();
	}

	function handleClickOutside(e: MouseEvent) {
		const target = e.target as HTMLElement;
		if (!target.closest('.example-picker')) {
			isOpen = false;
		}
	}
</script>

<svelte:window onclick={handleClickOutside} />

<div class="relative example-picker">
	<button
		onclick={toggle}
		class="px-3 py-1.5 text-sm rounded border border-[var(--color-border)] hover:bg-[var(--color-surface-hover)] transition-colors cursor-pointer"
	>
		Examples {isOpen ? '\u25B2' : '\u25BC'}
	</button>

	{#if isOpen}
		<div class="absolute top-full left-0 mt-1 w-72 max-h-80 overflow-y-auto rounded border border-[var(--color-border)] bg-[var(--color-surface)] shadow-xl z-50">
			{#if loading}
				<p class="p-3 text-sm text-[var(--color-text-muted)]">Loading...</p>
			{:else}
				{#each categoryOrder as cat}
					{@const items = grouped()[cat]}
					{#if items && items.length > 0}
						<div class="px-3 pt-2 pb-1 text-xs font-semibold text-[var(--color-text-muted)] uppercase tracking-wider">
							{categoryLabels[cat] ?? cat}
						</div>
						{#each items as ex}
							<button
								onclick={() => selectExample(ex.slug)}
								class="w-full text-left px-3 py-2 hover:bg-[var(--color-surface-hover)] transition-colors cursor-pointer"
							>
								<div class="text-sm font-medium">{ex.title}</div>
								<div class="text-xs text-[var(--color-text-muted)]">{ex.description}</div>
							</button>
						{/each}
					{/if}
				{/each}
			{/if}
		</div>
	{/if}
</div>
