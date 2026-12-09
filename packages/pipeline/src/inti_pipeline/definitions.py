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
FIELD_DEFINITIONS = {
    OFFER_ID: {
        "institution": ("NOMBRE_IES", "Nombre de la institución de educación superior tal como aparece en la fuente."),
        "institution_type": ("TIPO_IES", "Tipo de institución según SENESCYT, sin homologar."),
        "funding": ("TIPO_FINANCIAMIENTO", "Tipo de financiamiento declarado por la fuente."),
        "career": (
            "NOMBRE_CARRERA",
            "Denominación original de la carrera o programa; no se fusionan nombres parecidos.",
        ),
        "field": ("CAMPO_AMPLIO", "Campo amplio de conocimiento informado por la fuente."),
        "level": ("NIVEL_FORMACIÓN", "Nivel de formación tal como lo reporta la fuente."),
        "modality": ("MODALIDAD", "Modalidad de estudio original; DISTANCIA y A DISTANCIA se conservan separadas."),
        "province": ("PROVINCIA", "Provincia de la sede o extensión que oferta la carrera."),
        "canton": ("CANTÓN", "Cantón de la sede o extensión que oferta la carrera."),
        "status": ("ESTADO", "Estado VIGENTE/NO VIGENTE al corte de la fuente, no al día de consulta."),
        "record_id": ("derivado", "Identificador estable de Inti: SHA-256 truncado de la fila original."),
        "source_row": ("derivado", "Número de fila en la hoja original, para trazabilidad."),
        "period": ("derivado", "Fecha de corte extraída del encabezado del archivo oficial (AAAA-MM-DD)."),
    },
    REESS_ID: {
        "indicator_id": ("derivado", "Identificador estable de Inti para el indicador."),
        "name": ("derivado", "Nombre del indicador normalizado por Inti."),
        "period": ("encabezado de columna", "Mes de referencia (AAAA-MM)."),
        "value": ("celda", "Valor numérico convertido desde el texto original, sin redondeo adicional."),
        "unit": ("derivado", "Unidad de medida: personas, plazas, USD o USD por plaza."),
        "territory": ("derivado", "Ámbito territorial del resumen publicado; solo nacional."),
        "original_value": ("celda", "Texto exacto publicado por INEC, con su formato de miles y decimales."),
        "evidence_label": ("fila", "Etiqueta exacta de la fila en la tabla de INEC."),
    },
}
