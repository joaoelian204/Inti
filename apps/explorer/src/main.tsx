import { StrictMode, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import type { Dataset, Page } from "./api";
import { ErrorState } from "./components";
import { Education } from "./Education";
import { Labor } from "./Labor";
import { Sources } from "./Sources";
import { useResource } from "./useResource";
import "./styles.css";

function App() {
  const [tab, setTab] = useState(location.hash || "#educacion");
  const datasets = useResource<Page<Dataset>>("/v1/datasets");
  useEffect(() => {
    const update = () => setTab(location.hash || "#educacion");
    window.addEventListener("hashchange", update);
    return () => window.removeEventListener("hashchange", update);
  }, []);
  return <div className="page-shell">
    <a className="skip-link" href="#contenido">Saltar al contenido</a>
    <header className="site-header">
      <a className="brand" href="#educacion"><svg aria-hidden="true" viewBox="0 0 32 32" width="34" height="34"><circle cx="16" cy="16" r="7" fill="currentColor"/><path d="M16 1v5m0 20v5M1 16h5m20 0h5M5 5l4 4m14 14 4 4M27 5l-4 4M9 23l-4 4" fill="none" stroke="currentColor" strokeWidth="2"/></svg>Inti</a>
      <span className="brand-context">Educación superior y trabajo · Ecuador</span>
      <a href="/documentation/">Documentación</a>
    </header>
    <nav aria-label="Dimensiones de consulta">
      {[["#educacion", "Educación y territorio"], ["#trabajo", "Trabajo y evolución"], ["#fuentes", "Fuentes"]].map(([id, label]) =>
        <a key={id} href={id} aria-current={tab === id ? "page" : undefined}>{label}</a>)}
    </nav>
    <main id="contenido">
      {datasets.error && <ErrorState message={datasets.error} retry={datasets.retry}/>}
      {tab === "#trabajo" ? <Labor dataset={datasets.data?.items.find(d => d.dataset_id === "inec_reess")}/> :
       tab === "#fuentes" ? <Sources/> : <Education dataset={datasets.data?.items.find(d => d.dataset_id === "senescyt_oferta_ies")}/>}
    </main>
    <footer><strong>Inti</strong><p>Datos públicos con fuente, periodo y límites visibles. La información describe registros oficiales y no garantiza resultados laborales.</p><a href="/docs">API de consulta</a></footer>
  </div>;
}

createRoot(document.getElementById("root")!).render(<StrictMode><App/></StrictMode>);
