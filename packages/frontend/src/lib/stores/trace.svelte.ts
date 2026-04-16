/** Reactive stores for the execution trace and current step.
 *
 * These drive all visualization panels — when currentStep changes,
 * every panel re-renders with the new step's data.
 */

import { apiUrl } from '$lib/api';
import type { ExecutionTrace, TraceStep } from '$lib/types/trace';

// The full execution trace from the backend
let trace = $state<ExecutionTrace | null>(null);

// Current step index
let currentStepIndex = $state(0);

// Loading / error state
let isLoading = $state(false);
let apiError = $state<string | null>(null);

// Play/pause state (centralized so keyboard shortcuts can access it)
let isPlaying = $state(false);
let playSpeed = $state(500);
let playInterval: ReturnType<typeof setInterval> | null = null;

// Derived: current step
function getCurrentStep(): TraceStep | null {
	if (!trace || trace.steps.length === 0) return null;
	return trace.steps[currentStepIndex] ?? null;
}

// Derived: total steps
function getTotalSteps(): number {
	return trace?.total_steps ?? 0;
}

// Actions
function setTrace(newTrace: ExecutionTrace) {
	trace = newTrace;
	currentStepIndex = 0;
	apiError = newTrace.error;
	stopPlaying();
}

function clearTrace() {
	trace = null;
	currentStepIndex = 0;
	apiError = null;
	stopPlaying();
}

function stepForward() {
	if (trace && currentStepIndex < trace.steps.length - 1) {
		currentStepIndex++;
	}
}

function stepBackward() {
	if (currentStepIndex > 0) {
		currentStepIndex--;
	}
}

function goToStep(index: number) {
	if (trace && index >= 0 && index < trace.steps.length) {
		currentStepIndex = index;
	}
}

function goToFirst() {
	currentStepIndex = 0;
}

function goToLast() {
	if (trace) {
		currentStepIndex = trace.steps.length - 1;
	}
}

function startPlaying() {
	isPlaying = true;
	playInterval = setInterval(() => {
		if (!trace || currentStepIndex >= trace.steps.length - 1) {
			stopPlaying();
			return;
		}
		currentStepIndex++;
	}, playSpeed);
}

function stopPlaying() {
	isPlaying = false;
	if (playInterval) {
		clearInterval(playInterval);
		playInterval = null;
	}
}

function togglePlay() {
	if (isPlaying) {
		stopPlaying();
	} else {
		startPlaying();
	}
}

function setPlaySpeed(speed: number) {
	playSpeed = speed;
	if (isPlaying) {
		stopPlaying();
		startPlaying();
	}
}

async function executeCode(code: string) {
	isLoading = true;
	apiError = null;
	stopPlaying();

	try {
		const res = await fetch(apiUrl('/execute'), {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify({ code, max_steps: 500 }),
		});

		if (!res.ok) {
			const err = await res.json().catch(() => ({ detail: res.statusText }));
			throw new Error(err.detail || `HTTP ${res.status}`);
		}

		const data = await res.json();
		setTrace(data.trace);
	} catch (e) {
		apiError = e instanceof Error ? e.message : String(e);
	} finally {
		isLoading = false;
	}
}

// Export as a single store object for clean imports
export const traceStore = {
	get trace() { return trace; },
	get currentStepIndex() { return currentStepIndex; },
	get currentStep() { return getCurrentStep(); },
	get totalSteps() { return getTotalSteps(); },
	get isLoading() { return isLoading; },
	get apiError() { return apiError; },
	get isPlaying() { return isPlaying; },
	get playSpeed() { return playSpeed; },
	setTrace,
	clearTrace,
	stepForward,
	stepBackward,
	goToStep,
	goToFirst,
	goToLast,
	togglePlay,
	startPlaying,
	stopPlaying,
	setPlaySpeed,
	executeCode,
};
