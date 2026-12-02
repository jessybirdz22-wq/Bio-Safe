import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Bio Safe - Calculadora de Riesgo Alimentario",
    page_icon="❄️",
    layout="centered"
)

# --- ESTILOS PERSONALIZADOS (AZUL MARINO Y ROSA) ---
st.markdown("""
<style>
    /* Fondo general suave con toque rosado */
    .stApp {
        background-color: #FDF4F8;
        color: #0F2547;
    }

    /* Encabezado tipo banner */
    .biosafe-header {
        background: linear-gradient(135deg, #0F2547 0%, #1D3E73 100%);
        padding: 2rem 1.5rem;
        border-radius: 18px;
        text-align: center;
        color: #FFFFFF;
        border-bottom: 5px solid #EC4899;
        box-shadow: 0 8px 20px rgba(15, 37, 71, 0.15);
        margin-bottom: 1.8rem;
    }
    .biosafe-header h1 {
        color: #FFFFFF;
        margin: 0;
        font-size: 2.3rem;
        letter-spacing: 0.5px;
    }
    .biosafe-header p {
        color: #FBCFE8;
        margin-top: 0.5rem;
        margin-bottom: 0;
        font-size: 1rem;
    }

    /* Títulos y etiquetas en azul marino */
    h2, h3, label, .stMarkdown p {
        color: #0F2547 !important;
    }

    /* Botón principal en rosa con efecto azul marino al pasar el cursor */
    div.stButton > button[kind="primary"] {
        background-color: #EC4899;
        color: #FFFFFF;
        border: none;
        border-radius: 12px;
        padding: 0.65rem 1.2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.2s ease;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #0F2547;
        color: #FFFFFF;
        border: none;
    }

    /* Botones secundarios y de descarga */
    div.stDownloadButton > button, div.stButton > button:not([kind="primary"]) {
        background-color: #FFFFFF;
        color: #0F2547;
        border: 2px solid #0F2547;
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    div.stDownloadButton > button:hover, div.stButton > button:not([kind="primary"]):hover {
        background-color: #FCE7F3;
        border-color: #EC4899;
        color: #0F2547;
    }

    /* Tarjetas de resultado (semáforo) */
    .resultado-card {
        padding: 1.2rem 1.4rem;
        border-radius: 14px;
        margin-top: 1rem;
        margin-bottom: 0.6rem;
        box-shadow: 0 4px 12px rgba(15, 37, 71, 0.08);
    }
    .resultado-verde {
        background-color: #ECFDF5;
        border-left: 6px solid #10B981;
        color: #065F46;
    }
    .resultado-amarillo {
        background-color: #FFFBEB;
        border-left: 6px solid #F59E0B;
        color: #92400E;
    }
    .resultado-rojo {
        background-color: #FEF2F2;
        border-left: 6px solid #EF4444;
        color: #991B1B;
    }
    .resultado-titulo {
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }

    /* Separadores en tono rosa */
    hr {
        border-color: #F9A8D4 !important;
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
