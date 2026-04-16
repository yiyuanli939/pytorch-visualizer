/** Global keyboard shortcuts for step navigation.
 *
 * - Left/Right arrow: step backward/forward
 * - Space: toggle play/pause
 * - Home/End: first/last step
 *
 * Shortcuts are suppressed when the Monaco editor has focus.
 */

import { traceStore } from '$lib/stores/trace.svelte';

export function initKeyboardShortcuts() {
	function handler(e: KeyboardEvent) {
		// Don't intercept when typing in the Monaco editor or other inputs
		const target = e.target as HTMLElement;
		if (
			target.tagName === 'INPUT' ||
			target.tagName === 'TEXTAREA' ||
			target.closest('.monaco-editor')
		) {
			return;
		}

		// Only act when we have a trace
		if (traceStore.totalSteps === 0) return;

		switch (e.key) {
			case 'ArrowLeft':
				e.preventDefault();
				traceStore.stepBackward();
				break;
			case 'ArrowRight':
				e.preventDefault();
				traceStore.stepForward();
				break;
			case ' ':
				e.preventDefault();
				traceStore.togglePlay();
				break;
			case 'Home':
				e.preventDefault();
				traceStore.goToFirst();
				break;
			case 'End':
				e.preventDefault();
				traceStore.goToLast();
				break;
		}
	}

	if (typeof window !== 'undefined') {
		window.addEventListener('keydown', handler);
	}

	return () => {
		if (typeof window !== 'undefined') {
			window.removeEventListener('keydown', handler);
		}
	};
}
