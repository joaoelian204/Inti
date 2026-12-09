export type Page<T> = { items: T[]; total: number; limit: number; offset: number };
export type Career = { record_id: string; career: string; institution: string; institution_type: string;
  field: string; level: string; modality: string; province: string; canton: string; status: string; period: string; source_row: number };
export type Dataset = { dataset_id: string; version: string; status: string; row_count: number; periods: string[];
  source_url: string; retrieved_at: string; license: string; license_url: string; attribution: string;
  unit: string; coverage: string; limitations: string[]; public_eligible: boolean;
  dictionary: { field: string; type: string; source_field?: string; description?: string }[] };
export type Series = { indicator_id: string; name: string; period: string; value: number; unit: string; territory: string; original_value: string };
export type Source = { source_id: string; institution: string; product: string; official_url: string;
  verification_stage: string; notes: string[]; dataset: Dataset | null; connector_status: string;
  last_run: { status: string; error?: string } | null };

export async function get<T>(url: string, signal?: AbortSignal): Promise<T> {
  const response = await fetch(url, { signal });
  if (!response.ok) throw new Error("No se pudo consultar el catálogo. Reintenta en unos momentos.");
  return response.json() as Promise<T>;
}
