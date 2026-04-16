/** TypeScript types for the learning catalog. */

export interface TutorialMeta {
	slug: string;
	title: string;
	description: string;
	source: string;
	estimated_minutes: number;
	prerequisites: string[];
	status: 'implemented' | 'planned';
}

export interface Track {
	id: string;
	title: string;
	description: string;
	order: number;
	tutorials: TutorialMeta[];
}

export interface CatalogStats {
	total_tracks: number;
	total_tutorials: number;
	implemented: number;
	planned: number;
}
