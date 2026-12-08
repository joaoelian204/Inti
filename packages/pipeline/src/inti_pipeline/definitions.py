OFFER_ID = "senescyt_oferta_ies"
REESS_ID = "inec_reess"
SLUG = "base-de-datos-de-oferta-academica-de-ies"
CKAN_URL = f"https://www.datosabiertos.gob.ec/api/3/action/package_show?id={SLUG}"
REESS_URL = "https://www.ecuadorencifras.gob.ec/registro-empleo-seguridad-social/"
SOURCE_URLS = {OFFER_ID: f"https://www.datosabiertos.gob.ec/dataset/{SLUG}", REESS_ID: REESS_URL}
HEADERS = (
    "NOMBRE_IES",
    "TIPO_IES",
    "TIPO_FINANCIAMIENTO",
    "NOMBRE_CARRERA",
    "CAMPO_AMPLIO",
    "NIVEL_FORMACIÓN",
    "MODALIDAD",
    "PROVINCIA",
    "CANTÓN",
    "ESTADO",
)
FIELDS = (
    "institution",
    "institution_type",
    "funding",
    "career",
    "field",
    "level",
    "modality",
    "province",
    "canton",
    "status",
)
OFFER_LIMITS = [
    "Corte histórico: el estado VIGENTE corresponde al corte de la fuente, no al día de consulta.",
    "La fuente advierte que la oferta está en validación y depuración entre CES y SENESCYT.",
    "No se homologan niveles, modalidades ni nombres parecidos.",
    "El portal declara CC BY-NC 2.0 y el perfil CC BY 4.0: consulta local no comercial; publicación general bloqueada.",
]
LABOR_LIMITS = [
    "Resumen nacional de empleo registrado; no representa todo el empleo ni vacantes.",
    "Las plazas y las personas no son unidades intercambiables.",
    "Salario promedio por plaza registrada; no es salario por carrera ni salario neto.",
    "Se transcribe el resumen visible de INEC; no se estima desde microdatos.",
]
METRICS = {
    "Empleo registrado": ("registered_employment", "Empleo registrado", "personas"),
    "Plazas de empleo registrado": ("registered_positions", "Plazas de empleo registrado", "plazas"),
    "Masa Salarial (USD)": ("wage_bill", "Masa salarial", "USD"),
    "Salario promedio (USD)": ("average_wage", "Salario promedio por plaza", "USD por plaza"),
}
