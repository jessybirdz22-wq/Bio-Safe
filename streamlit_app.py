import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Bio Safe - Calculadora de Riesgo Alimentario",
    page_icon="❄️",
    layout="centered"
)

# --- ESTILOS PERSONALIZADOS (AZUL MARINO, ROSA PALO Y VERDE OLIVA CLARO) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    /* Tipografía minimalista en toda la app */
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #FAF8F6 !important;
        color: #14284B !important;
    }

    /* Cambiar la barra superior negra de Streamlit */
    header[data-testid="stHeader"] {
        background-color: #FAF8F6 !important;
        border-bottom: 1px solid #DCE3D0;
    }
    header[data-testid="stHeader"] * {
        color: #14284B !important;
        fill: #14284B !important;
    }

    /* Banner principal en azul marino con acento rosa palo */
    .biosafe-header {
        background: linear-gradient(135deg, #14284B 0%, #1F3B68 100%);
        padding: 2.1rem 1.5rem;
        border-radius: 20px;
        text-align: center;
        border-bottom: 5px solid #C98A8E;
        box-shadow: 0 10px 25px rgba(20, 40, 75, 0.12);
        margin-bottom: 2rem;
    }
    .biosafe-header h1 {
        color: #FFFFFF !important;
        margin: 0 !important;
        font-size: 2.2rem !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px;
    }
    .biosafe-header p {
        color: #F2D7D9 !important;
        margin-top: 0.55rem !important;
        margin-bottom: 0 !important;
        font-size: 0.98rem !important;
        font-weight: 400 !important;
    }

    /* Títulos y etiquetas en azul marino */
    h1, h2, h3, label, .stMarkdown p {
        color: #14284B !important;
    }
    label p {
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        color: #14284B !important;
    }

    /* Quitar color negro de selectbox, inputs de texto y números */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #B7C4A4 !important;
        border-radius: 12px !important;
        color: #14284B !important;
    }
    div[data-baseweb="select"] *,
    div[data-baseweb="input"] input,
    div[data-baseweb="base-input"] input {
        color: #14284B !important;
        -webkit-text-fill-color: #14284B !important;
        background-color: transparent !important;
    }
    /* Botones + y - de los campos numéricos */
    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {
        background-color: #EEF2E6 !important;
        color: #14284B !important;
        border: none !important;
    }
    button[data-testid="stNumberInputStepDown"]:hover,
    button[data-testid="stNumberInputStepUp"]:hover {
        background-color: #DCE3D0 !important;
    }

    /* Menú desplegable abierto */
    ul[data-baseweb="menu"] {
        background-color: #FFFFFF !important;
        border: 1px solid #B7C4A4 !important;
    }
    ul[data-baseweb="menu"] li {
        color: #14284B !important;
    }
    ul[data-baseweb="menu"] li:hover {
        background-color: #F7ECEC !important;
    }

    /* Botón principal en rosa palo */
    div.stButton > button[kind="primary"] {
        background-color: #C98A8E !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.7rem 1.2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        box-shadow: 0 4px 12px rgba(201, 138, 142, 0.35);
        transition: all 0.2s ease;
    }
    div.stButton > button[kind="primary"] p {
        color: #FFFFFF !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #14284B !important;
        box-shadow: 0 4px 14px rgba(20, 40, 75, 0.25);
    }

    /* Botones secundarios y de descarga en verde oliva claro */
    div.stDownloadButton > button,
    div.stButton > button:not([kind="primary"]) {
        background-color: #EEF2E6 !important;
        color: #14284B !important;
        border: 1.5px solid #A3B18A !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease;
    }
    div.stDownloadButton > button p,
    div.stButton > button:not([kind="primary"]) p {
        color: #14284B !important;
    }
    div.stDownloadButton > button:hover,
    div.stButton > button:not([kind="primary"]):hover {
        background-color: #F7ECEC !important;
        border-color: #C98A8E !important;
    }

    /* Tarjetas de historial (Expander) */
    div[data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #DCE3D0 !important;
        border-radius: 14px !important;
        overflow: hidden;
    }
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p {
        color: #14284B !important;
        font-weight: 600 !important;
    }

    /* Alertas informativas */
    div[data-testid="stAlert"] {
        background-color: #EEF2E6 !important;
        border: 1px solid #B7C4A4 !important;
        border-radius: 12px !important;
    }
    div[data-testid="stAlert"] p {
        color: #14284B !important;
    }

    /* Tarjetas de resultado (semáforo) */
    .resultado-card {
        padding: 1.25rem 1.4rem;
        border-radius: 14px;
        margin-top: 1rem;
        margin-bottom: 0.6rem;
        box-shadow: 0 4px 14px rgba(20, 40, 75, 0.06);
    }
    .resultado-verde {
        background-color: #EEF4E8;
        border-left: 6px solid #7A9A65;
        color: #2B4220;
    }
    .resultado-amarillo {
        background-color: #FDF6E7;
        border-left: 6px solid #D99B38;
        color: #6B470B;
    }
    .resultado-rojo {
        background-color: #FBECEF;
        border-left: 6px solid #C85A68;
        color: #7A2330;
    }
    .resultado-titulo {
        font-size: 1.1rem;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    /* Texto pequeño (caption) y líneas divisoras */
    div[data-testid="stCaptionContainer"] p {
        color: #4A5D7A !important;
    }
    hr {
        border-color: #DCE3D0 !important;
    }
</style>
""", unsafe_allow_html=True)

# --- DATOS FIJOS DE CONFIGURACIÓN ---
MODULOS = ("Transporte Logístico", "Entorno Doméstico")

ALIMENTOS = {
    "Cárnicos (Límite: 4.0 °C)": ("Cárnicos", 4.0),
    "Lácteos (Límite: 4.0 °C)": ("Lácteos", 4.0),
    "Vegetales/Frutas (Límite: 8.0 °C)": ("Vegetales/Frutas", 8.0),
    "Configuración personalizada": None
}

# --- FUNCIÓN DE CÁLCULO DE RIESGO ---
def calcular_riesgo(temp, tiempo, temp_limite, modulo):
    if temp <= temp_limite:
        return (
            "[VERDE - RIESGO BAJO]",
            "Cadena de frío estable. El alimento es seguro para su consumo o re-almacenamiento.",
            0.0,
            "verde"
        )

    exceso_temp = temp - temp_limite
    factor = 1.5 if modulo == 1 else 1.0
    indice_riesgo = exceso_temp * tiempo * factor

    if tiempo > 4.0 or indice_riesgo >= 40:
        return (
            "[ROJO - RIESGO ALTO]",
            "Peligro biológico por alta proliferación bacteriana. Desechar producto inmediatamente.",
            round(indice_riesgo, 2),
            "rojo"
        )
    elif indice_riesgo >= 10:
        return (
            "[AMARILLO - RIESGO MEDIO]",
            "Ruptura térmica moderada. Requiere consumo o cocción inmediata; no volver a refrigerar.",
            round(indice_riesgo, 2),
            "amarillo"
        )
    else:
        return (
            "[VERDE - RIESGO BAJO]",
            "Cadena de frío estable. El alimento es seguro para su consumo o re-almacenamiento.",
            round(indice_riesgo, 2),
            "verde"
        )

# --- FUNCIÓN PARA GENERAR EL ARCHIVO .TXT ---
def generar_texto_historial(historial):
    texto = "=== HISTORIAL DE EVALUACIONES BIO SAFE ===\n\n"
    for numero, reg in enumerate(historial, start=1):
        texto += f"--- Evaluación #{numero} ---\n"
        texto += f"Entorno:     {reg['modulo']}\n"
        texto += f"Alimento:    {reg['alimento']}\n"
        texto += f"Temperatura: {reg['temperatura']} °C\n"
        texto += f"Tiempo:      {reg['tiempo']} h\n"
        texto += f"Semáforo:    {reg['semaforo']}\n"
        texto += f"Veredicto:   {reg['veredicto']}\n\n"
    return texto

# Inicializar historial en la sesión
if "historial" not in st.session_state:
    st.session_state.historial = []

# --- ENCABEZADO VISUAL ---
st.markdown("""
<div class="biosafe-header">
    <h1>❄️ Bio Safe</h1>
    <p>Calculadora de Riesgo Alimentario · Control de Cadena de Frío</p>
</div>
""", unsafe_allow_html=True)

# --- FORMULARIO DE EVALUACIÓN ---
entorno_seleccionado = st.selectbox("1. Módulo de evaluación", MODULOS)
modulo_num = 1 if entorno_seleccionado == MODULOS[0] else 2

opcion_alimento = st.selectbox("2. Categoría de alimento", list(ALIMENTOS.keys()))

if opcion_alimento == "Configuración personalizada":
    col_a, col_b = st.columns(2)
    with col_a:
        nombre_alimento = st.text_input("Nombre del alimento", placeholder="Ej. Pescado")
    with col_b:
        temp_limite = st.number_input("Temperatura máxima segura (°C)", min_value=-20.0, max_value=25.0, value=4.0, step=0.5)
else:
    nombre_alimento, temp_limite = ALIMENTOS[opcion_alimento]

col1, col2 = st.columns(2)
with col1:
    temp = st.number_input("Temperatura de exposición (°C)", min_value=-20.0, max_value=60.0, value=10.0, step=0.5)
with col2:
    tiempo = st.number_input("Tiempo de exposición (horas)", min_value=0.1, max_value=72.0, value=1.0, step=0.5)

if st.button("❄️ Evaluar riesgo", type="primary", use_container_width=True):
    if not nombre_alimento.strip():
        st.error("Por favor, ingresa el nombre del alimento personalizado.")
    else:
        semaforo, veredicto, indice, color = calcular_riesgo(temp, tiempo, temp_limite, modulo_num)

        st.markdown(f"""
        <div class="resultado-card resultado-{color}">
            <div class="resultado-titulo">{semaforo}</div>
            <div>{veredicto}</div>
        </div>
        """, unsafe_allow_html=True)

        st.caption(f"Límite seguro: {temp_limite} °C | Índice de riesgo calculado: {indice}")

        st.session_state.historial.append({
            "modulo": entorno_seleccionado,
            "alimento": nombre_alimento.strip(),
            "temperatura": temp,
            "tiempo": tiempo,
            "semaforo": semaforo,
            "veredicto": veredicto
        })

# --- HISTORIAL Y EXPORTACIÓN ---
st.divider()
st.subheader("Historial de evaluaciones")

if len(st.session_state.historial) == 0:
    st.info("Aún no hay evaluaciones registradas en esta sesión.")
else:
    for i, reg in enumerate(reversed(st.session_state.historial), start=1):
        num_real = len(st.session_state.historial) - i + 1
        with st.expander(f"Evaluación #{num_real} — {reg['alimento']} ({reg['semaforo']})"):
            st.write(f"**Entorno:** {reg['modulo']}")
            st.write(f"**Temperatura:** {reg['temperatura']} °C")
            st.write(f"**Tiempo:** {reg['tiempo']} h")
            st.write(f"**Veredicto:** {reg['veredicto']}")

    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        st.download_button(
            label="Descargar historial (.txt)",
            data=generar_texto_historial(st.session_state.historial),
            file_name="historial_biosafe.txt",
            mime="text/plain",
            use_container_width=True
        )
    with col_btn2:
        if st.button("Limpiar historial", use_container_width=True):
            st.session_state.historial = []
            st.rerun()
