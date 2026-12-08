import type { Dataset } from "./api";

export function ErrorState({ message, retry }: { message: string; retry: () => void }) {
  return <div role="alert" className="notice"><p>{message}</p><button onClick={retry}>Reintentar</button></div>;
}

export function Provenance({ dataset }: { dataset: Dataset }) {
  return <section className="provenance" aria-label="Procedencia y límites">
    <h2>Fuente y alcance</h2>
    <dl><div><dt>Fuente</dt><dd><a href={dataset.source_url} target="_blank" rel="noreferrer">{dataset.attribution}</a></dd></div>
      <div><dt>Corte o periodos</dt><dd>{dataset.periods.join(", ")}</dd></div>
      <div><dt>Cobertura</dt><dd>{dataset.coverage}</dd></div>
      <div><dt>Recuperado</dt><dd>{new Date(dataset.retrieved_at).toLocaleDateString("es-EC")}</dd></div>
      <div><dt>Licencia</dt><dd><a href={dataset.license_url} target="_blank" rel="noreferrer">{dataset.license}</a></dd></div></dl>
    <ul>{dataset.limitations.map(limit => <li key={limit}>{limit}</li>)}</ul>
    <div className="downloads"><span>Descargar con metadatos:</span>
      {(["csv", "parquet", "json"] as const).map(format =>
        <a key={format} href={`/v1/datasets/${dataset.dataset_id}/download/${format}`}>{format.toUpperCase()}</a>)}
      <a href={`/v1/datasets/${dataset.dataset_id}`} target="_blank" rel="noreferrer">Ficha y hashes</a>
    </div>
  </section>;
}
