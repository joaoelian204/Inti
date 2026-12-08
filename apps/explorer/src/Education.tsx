import { useState, type FormEvent } from "react";
import type { Career, Dataset, Page } from "./api";
import { ErrorState, Provenance } from "./components";
import { useResource } from "./useResource";

const PAGE_SIZE = 20;

export function Education({ dataset }: { dataset?: Dataset }) {
  const [query, setQuery] = useState("");
  const [search, setSearch] = useState("");
  const [province, setProvince] = useState("");
  const [modality, setModality] = useState("");
  const [status, setStatus] = useState("");
  const [offset, setOffset] = useState(0);
  const [selected, setSelected] = useState<Career>();
  const facets = useResource<Record<string, string[]>>("/v1/careers/facets");
  const params = new URLSearchParams({ q: search, province, modality, status, offset: String(offset), limit: String(PAGE_SIZE) });
  const results = useResource<Page<Career>>("/v1/careers?" + params);
  function submit(event: FormEvent) { event.preventDefault(); setSearch(query.trim()); setOffset(0); setSelected(undefined); }
  function filter(setter: (value: string) => void, value: string) { setter(value); setOffset(0); setSelected(undefined); }
  return <section aria-labelledby="education-title">
    <div className="section-intro"><h1 id="education-title">Explora la oferta académica</h1>
      <p>Busca una carrera y conoce dónde se ofrece, su modalidad y el estado reportado por la fuente.</p></div>
    {dataset && <p className="notice">Corte {dataset.periods[0]} · Consulta local no comercial. El estado corresponde a ese corte; confirma la oferta actual con la institución.</p>}
    <form className="search-form" onSubmit={submit}>
      <label htmlFor="career-search">Carrera o institución</label>
      <div className="search-row"><input id="career-search" type="search" value={query} onChange={e => setQuery(e.target.value)} placeholder="Software, enfermería, universidad…" maxLength={150}/>
        <button type="submit">Buscar</button></div>
      <div className="filters">{[
        { id: "province", label: "Provincia", value: province, setter: setProvince },
        { id: "modality", label: "Modalidad", value: modality, setter: setModality },
        { id: "status", label: "Estado al corte", value: status, setter: setStatus },
      ].map(item => <div key={item.id}><label htmlFor={`filter-${item.id}`}>{item.label}</label>
        <select id={`filter-${item.id}`} value={item.value} onChange={e => filter(item.setter, e.target.value)}>
          <option value="">Todas las opciones</option>{facets.data?.[item.id]?.map(value => <option key={value}>{value}</option>)}
        </select></div>)}</div>
    </form>
    {facets.error && <ErrorState message={facets.error} retry={facets.retry}/>}
    {results.error ? <ErrorState message={results.error} retry={results.retry}/> : <>
      <p className="result-count" role="status">{results.loading ? "Consultando oferta…" : `${results.data?.total.toLocaleString("es-EC") ?? 0} registros de oferta`}</p>
      {!results.loading && !results.data?.total && <p className="empty">{dataset ? "No hay coincidencias. Prueba otro nombre o quita un filtro." : "No hay oferta disponible en este perfil. Consulta el estado en Fuentes."}</p>}
      {!!results.data?.total && <div className="table-scroll" tabIndex={0} aria-label="Resultados de oferta académica">
        <table aria-busy={results.loading}><caption>Denominaciones originales de SENESCYT. Una fila representa una oferta, no una persona.</caption>
          <thead><tr><th scope="col">Carrera / programa</th><th scope="col">Institución</th><th scope="col">Ubicación</th><th scope="col">Modalidad</th><th scope="col">Consulta</th></tr></thead>
          <tbody>{results.data.items.map(row => <tr key={row.record_id}><td><strong>{row.career}</strong><small>{row.level}</small></td>
            <td>{row.institution}<small>{row.status}</small></td><td>{row.province}<small>{row.canton}</small></td><td>{row.modality}</td>
            <td><button className="text-button" onClick={() => setSelected(row)} aria-label={`Ver ficha de ${row.career} en ${row.institution}`}>Ver ficha</button></td></tr>)}</tbody>
        </table></div>}
      {!!results.data?.total && <div className="pagination">
        <button disabled={offset === 0 || results.loading} onClick={() => setOffset(value => Math.max(0, value - PAGE_SIZE))}>Anterior</button>
        <span>{offset + 1}–{Math.min(offset + PAGE_SIZE, results.data.total)} de {results.data.total.toLocaleString("es-EC")}</span>
        <button disabled={offset + PAGE_SIZE >= results.data.total || results.loading} onClick={() => setOffset(value => value + PAGE_SIZE)}>Siguiente</button></div>}
    </>}
    {selected && <section className="detail" aria-label="Ficha de oferta">
      <div className="detail-heading"><h2>{selected.career}</h2><button onClick={() => setSelected(undefined)}>Cerrar ficha</button></div>
      <p>{selected.institution} · {selected.province}, {selected.canton}</p>
      <dl><div><dt>Nivel original</dt><dd>{selected.level}</dd></div><div><dt>Campo original</dt><dd>{selected.field}</dd></div>
        <div><dt>Modalidad</dt><dd>{selected.modality}</dd></div><div><dt>Estado</dt><dd>{selected.status}</dd></div>
        <div><dt>Evidencia</dt><dd>Hoja OFERTA, fila {selected.source_row}, corte {selected.period}</dd></div></dl>
      <p>No hay datos validados de salario, empleabilidad o matrícula para atribuir a esta oferta.</p>
      <a href="/v1/methodologies/senescyt_oferta_ies" target="_blank" rel="noreferrer">Consultar ficha metodológica</a>
    </section>}
    {dataset && <Provenance dataset={dataset}/>}
  </section>;
}
