import type { Page, Source } from "./api";
import { ErrorState } from "./components";
import { useResource } from "./useResource";

const labels: Record<string, string> = { identified: "Identificada", downloaded: "Descargada", inspected: "Inspeccionada", validated: "Validada para uso local", published: "Publicada" };

export function Sources() {
  const resource = useResource<Page<Source>>("/v1/sources?limit=100");
  return <section><div className="section-intro"><h1>Fuentes y cobertura</h1><p>Qué podemos consultar y qué sigue pendiente de verificación.</p></div>
    {resource.error ? <ErrorState message={resource.error} retry={resource.retry}/> : resource.loading ? <p role="status">Cargando fuentes…</p> :
      <div className="source-list">{resource.data?.items.map(source => <article key={source.source_id}>
        <div className="source-heading"><h2><a href={source.official_url} target="_blank" rel="noreferrer">{source.product}</a></h2>
          <span className={source.dataset ? "badge ready" : "badge"}>{labels[source.verification_stage] ?? source.verification_stage}</span></div>
        <p>{source.institution}{source.dataset && ` · ${source.dataset.row_count.toLocaleString("es-EC")} registros · ${source.dataset.license}`}</p>
        {source.connector_status === "pending" && <p className="muted">Integración pendiente. Aún no alimenta los resultados del explorador.</p>}
        {source.last_run?.status === "failed" && <p className="notice">Falló la última actualización. {source.dataset ? "Se conserva el corte validado anterior." : "No hay un corte disponible."}</p>}
        <ul>{(source.dataset?.limitations ?? source.notes).map(note => <li key={note}>{note}</li>)}</ul>
      </article>)}</div>}
  </section>;
}
