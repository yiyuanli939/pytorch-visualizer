/** TypeScript types for the tutorial system. */

export interface TutorialStepAnnotation {
	step_range: [number, number];
	title: string;
	explanation: string;
}

export interface TutorialSourceDetails {
	label: string;
	url: string;
	repo: string;
	path: string;
	paper_title?: string;
	paper_url?: string;
}

export interface TutorialSummary {
	slug: string;
	title: string;
	description: string;
	category: string;
	estimated_minutes: number;
	prerequisites: string[];
}

export interface Tutorial extends TutorialSummary {
	code: string;
	annotations: TutorialStepAnnotation[];
	difficulty?: string;
	track?: string;
	key_concepts?: string[];
	learning_objectives?: string[];
	trace_validated?: boolean;
	source_details?: TutorialSourceDetails;
}

export interface ExampleSummary {
	slug: string;
	title: string;
	description: string;
	category: string;
}

export interface Example extends ExampleSummary {
	code: string;
}
