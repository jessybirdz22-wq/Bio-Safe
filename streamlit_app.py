import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Bio Safe - Calculadora de Riesgo Alimentario",
    page_icon="🛡️",
    layout="centered"
)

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

# Inicializar historial en la sesión de Streamlit
if "historial" not in st.session_state:
    st.session_state.historial = []

# --- INTERFAZ PRINCIPAL ---
st.title("🛡️ Bio Safe")
st.subheader("Calculadora de Riesgo Alimentario")
st.write(
    "Evalúa el riesgo de deterioro y proliferación microbiana tras una ruptura "
    "en la cadena de frío en transporte logístico o entorno doméstico."
)

st.divider()

# 1. Módulo de evaluación
entorno_seleccionado = st.selectbox("1. Módulo de evaluación", MODULOS)
modulo_num = 1 if entorno_seleccionado == MODULOS[0] else 2

# 2. Categoría de alimento
opcion_alimento = st.selectbox("2. Categoría de alimento", list(ALIMENTOS.keys()))

if opcion_alimento == "Configuración personalizada":
    col_a, col_b = st.columns(2)
    with col_a:
        nombre_alimento = st.text_input("Nombre del alimento", placeholder="Ej. Pescado")
    with col_b:
        temp_limite = st.number_input("Temperatura máxima segura (°C)", min_value=-20.0, max_value=25.0, value=4.0, step=0.5)
else:
    nombre_alimento, temp_limite = ALIMENTOS[opcion_alimento]

# 3. Temperatura y tiempo de exposición
col1, col2 = st.columns(2)
with col1:
    temp = st.number_input("Temperatura de exposición (°C)", min_value=-20.0, max_value=60.0, value=10.0, step=0.5)
with col2:
    tiempo = st.number_input("Tiempo de exposición (horas)", min_value=0.1, max_value=72.0, value=1.0, step=0.5)

# Botón de evaluación
if st.button("Evaluar riesgo", type="primary", use_container_width=True):
    if not nombre_alimento.strip():
        st.error("Por favor, ingresa el nombre del alimento personalizado.")
    else:
        semaforo, veredicto, indice, color = calcular_riesgo(temp, tiempo, temp_limite, modulo_num)

        # Mostrar semáforo visual
        if color == "verde":
            st.success(f"**{semaforo}**\n\n{veredicto}")
        elif color == "amarillo":
            st.warning(f"**{semaforo}**\n\n{veredicto}")
        else:
            st.error(f"**{semaforo}**\n\n{veredicto}")

        st.caption(f"Límite seguro: {temp_limite} °C | Índice de riesgo calculado: {indice}")

        # Guardar en el historial de la sesión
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
st.subheader("📋 Historial de evaluaciones")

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
            label="📥 Descargar historial (.txt)",
            data=generar_texto_historial(st.session_state.historial),
            file_name="historial_biosafe.txt",
            mime="text/plain",
            use_container_width=True
        )
    with col_btn2:
        if st.button("🗑️ Limpiar historial", use_container_width=True):
            st.session_state.historial = []
            st.rerun()
