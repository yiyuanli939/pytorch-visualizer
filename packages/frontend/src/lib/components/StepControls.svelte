<!--
  Step navigation controls — forward, backward, play, and step slider.
  Uses centralized play state from traceStore.
-->
<script lang="ts">
	import { traceStore } from '$lib/stores/trace.svelte';

	function handleSlider(e: Event) {
		const value = parseInt((e.target as HTMLInputElement).value);
		traceStore.goToStep(value);
	}

	function handleSpeedChange(e: Event) {
		traceStore.setPlaySpeed(parseInt((e.target as HTMLInputElement).value));
	}

	const hasTrace = $derived(traceStore.totalSteps > 0);
	const currentCode = $derived(traceStore.currentStep?.code_context ?? '');
</script>

{#if hasTrace}
	<div class="flex items-center gap-3 px-4 py-2 bg-[var(--color-surface)] border-t border-[var(--color-border)] shrink-0">
		<!-- Step buttons -->
		<div class="flex items-center gap-1">
			<button onclick={() => traceStore.goToFirst()} class="step-btn" title="First step (Home)">
				&#x23EE;
			</button>
			<button onclick={() => traceStore.stepBackward()} class="step-btn" title="Previous step (Left arrow)">
				&#x23F4;
			</button>
			<button onclick={() => traceStore.togglePlay()} class="step-btn text-lg" title="{traceStore.isPlaying ? 'Pause' : 'Play'} (Space)">
				{traceStore.isPlaying ? '\u23F8' : '\u23F5'}
			</button>
			<button onclick={() => traceStore.stepForward()} class="step-btn" title="Next step (Right arrow)">
				&#x23F5;
			</button>
			<button onclick={() => traceStore.goToLast()} class="step-btn" title="Last step (End)">
				&#x23ED;
			</button>
		</div>

		<!-- Step counter -->
		<span class="text-sm text-[var(--color-text-muted)] whitespace-nowrap">
			Step <strong class="text-[var(--color-text)]">{traceStore.currentStepIndex + 1}</strong> / {traceStore.totalSteps}
		</span>

		<!-- Step slider -->
		<input
			type="range"
			min="0"
			max={traceStore.totalSteps - 1}
			value={traceStore.currentStepIndex}
			oninput={handleSlider}
			class="flex-1 accent-[var(--color-accent)]"
		/>

		<!-- Speed control -->
		<div class="flex items-center gap-1">
			<span class="text-xs text-[var(--color-text-muted)]">Speed:</span>
			<input
				type="range"
				min="50"
				max="2000"
				step="50"
				value={traceStore.playSpeed}
				oninput={handleSpeedChange}
				class="w-16 accent-[var(--color-accent)]"
			/>
		</div>

		<!-- Current line of code -->
		<code class="text-xs text-[var(--color-tensor)] truncate max-w-xs">
			{currentCode}
		</code>
	</div>
{/if}

{#if traceStore.apiError}
	<div class="px-4 py-2 bg-red-900/30 border-t border-red-700 text-sm text-red-300 shrink-0">
		Error: {traceStore.apiError}
	</div>
{/if}

<style>
	.step-btn {
		width: 32px;
		height: 32px;
		display: flex;
		align-items: center;
		justify-content: center;
		border-radius: 4px;
		background: var(--color-surface-hover);
		color: var(--color-text);
		cursor: pointer;
		transition: background 0.15s;
		border: none;
		font-size: 14px;
	}
	.step-btn:hover {
		background: var(--color-accent);
	}
</style>
