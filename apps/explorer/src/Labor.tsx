import { useState } from "react";
import type { Dataset, Page, Series } from "./api";
import { ErrorState, Provenance } from "./components";
import { useResource } from "./useResource";

export function Labor({ dataset }: { dataset?: Dataset }) {
  const resource = useResource<Page<Series>>("/v1/series?limit=100");
  const [metric, setMetric] = useState("registered_employment");
  const records = resource.data?.items ?? [];
  const options = [...new Map(records.map(row => [row.indicator_id, row.name])).entries()];
  const selected = records.filter(row => row.indicator_id === metric).sort((a, b) => a.period.localeCompare(b.period));
  const maximum = Math.max(...selected.map(row => row.value), 1);
  return <section>
    <div className="section-intro"><h1>Contexto laboral nacional</h1><p>Empleo registrado en la seguridad social. Series oficiales por mes, sin atribuirlas a una carrera.</p></div>
    {resource.error ? <ErrorState message={resource.error} retry={resource.retry}/> : resource.loading ? <p role="status">Consultando series…</p> : !records.length ? <p className="empty">No hay series validadas disponibles.</p> : <>
      <div className="metric-select"><label htmlFor="metric-indicator">Indicador</label><select id="metric-indicator" value={metric} onChange={e => setMetric(e.target.value)}>{options.map(([id, name]) => <option key={id} value={id}>{name}</option>)}</select></div>
      <h2>{selected[0]?.name}</h2>
      <p>{selected[0]?.unit} · Ecuador · Transcripción de INEC</p>
      <div className="series-chart" aria-hidden="true">{selected.map(row => <div className="series-bar" key={row.period}><span>{row.period}</span><div><i style={{ width: `${row.value / maximum * 100}%` }}/></div><strong>{row.value.toLocaleString("es-EC")}</strong></div>)}</div>
      <div className="table-scroll"><table><caption>Datos de la gráfica. Escala desde cero; los valores se mantienen en su unidad original.</caption>
        <thead><tr><th scope="col">Periodo</th><th scope="col">Valor oficial</th><th scope="col">Unidad</th></tr></thead>
        <tbody>{selected.map(row => <tr key={row.period}><th scope="row">{row.period}</th><td>{row.original_value}</td><td>{row.unit}</td></tr>)}</tbody></table></div>
      <p className="notice">Esta evolución describe el resumen publicado. No permite estimar demanda de contratación ni el salario de los graduados de una carrera.</p>
    </>}
    {dataset && <Provenance dataset={dataset}/>}
  </section>;
}
