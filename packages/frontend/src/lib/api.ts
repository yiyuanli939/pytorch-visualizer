import { env } from '$env/dynamic/public';

const normalizedBaseUrl = (env.PUBLIC_API_BASE_URL ?? '').trim().replace(/\/$/, '');

export function apiUrl(path: string): string {
	const normalizedPath = path.startsWith('/') ? path : `/${path}`;
	return normalizedBaseUrl ? `${normalizedBaseUrl}${normalizedPath}` : `/api${normalizedPath}`;
}
