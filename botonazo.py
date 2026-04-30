import streamlit as st
import time

# Configuración inicial de la página
st.set_page_config(page_title="Cien Mexicanos Dijeron - Dinámica", layout="wide")

# --- LÓGICA DE MEMORIA COMPARTIDA ---
# Esto permite que el primero que presione el botón bloquee a los demás en todos los dispositivos
@st.cache_resource
def obtener_estado_global():
    return {"equipo_ganador": None, "hora": None}

estado_compartido = obtener_estado_global()

# Inicializar estado local (esto sí es individual para el admin)
if 'pregunta_actual' not in st.session_state:
    st.session_state.pregunta_actual = 0

# --- BASE DE DATOS DE PREGUNTAS ---
preguntas_db = [
    {
        "pregunta": "¿Qué filósofos fueron mencionados en la exposición?",
        "respuestas": [("Sócrates", 40), ("Platón", 30), ("Aristóteles", 20), ("Immanuel Kant", 10)]
    },
    {
        "pregunta": "Menciona uno de los valores dichos en la presentación",
        "respuestas": [("Justicia", 50), ("Fe", 25), ("Diversión", 15), ("Belleza", 10)]
    },
    {
        "pregunta": "Menciona alguno de los 5 fundamentos de la ética y la moral",
        "respuestas": [("La persona", 40), ("Los valores", 25), ("La razón", 20), ("La libertad", 10), ("La responsabilidad", 5)]
    },
    {
        "pregunta": "Menciona las ramas de la ética",
        "respuestas": [("Normativa", 50), ("Aplicada", 25), ("Descriptiva", 15), ("Metaética", 10)]
    },
    {
        "pregunta": "Menciona una diferencia entre ética y moral",
        "respuestas": [("La ética es una reflexión, moral es un conjunto de normas", 50), ("La ética se aplica razonando, la moral se impone", 25), ("La ética busca ser imperecedora, la moral depende de las circunstancias", 15), ("La moral es un grupo de personas, la ética es individual", 10)]
    },
    {
        "pregunta": "Menciona alguno de los criterios dados para el 'Cálculo de la felicidad' según Bentham (Utilitarismo)",
        "respuestas": [("Intensidad/Duración", 50), ("Certeza/Proximidad", 25), ("Fecundidad/pureza", 15), ("Extensión", 10)]
    }
]

st.title("🇲🇽 Cien Mexicanos Dijeron: Dinámica Ética")

# Pestañas para separar roles
tab1, tab2 = st.tabs(["🎮 Panel de Jugadores", "⚙️ Administrador"])

with tab1:
    st.header("¡Presiona el botón rápido!")
    nombre_equipo = st.text_input("Nombre de tu equipo:", key="equipo_input")
    
    if st.button("¡BOTONAZO!", use_container_width=True, type="primary"):
        if not nombre_equipo:
            st.error("Por favor, escribe el nombre de tu equipo primero.")
        elif estado_compartido["equipo_ganador"] is None:
            estado_compartido["equipo_ganador"] = nombre_equipo
            estado_compartido["hora"] = time.time()
            st.balloons()
        
    if estado_compartido["equipo_ganador"]:
        st.warning(f"🚨 ¡{estado_compartido['equipo_ganador']} tiene el turno! 🚨")
    else:
        st.info("Esperando el primer botonazo...")

with tab2:
    st.header("Control del Juego")
    
    # Pedir contraseña para ver esta sección
    password = st.text_input("Introduce la clave de admin para controlar el juego:", type="password")
    
    if password == "1234": # <-- Aquí puedes cambiar la clave por la que quieras
        idx = st.session_state.pregunta_actual
        st.subheader(f"Pregunta {idx + 1}: {preguntas_db[idx]['pregunta']}")
        
        # Mostrar respuestas
        cols = st.columns(2)
        for i, (resp, puntos) in enumerate(preguntas_db[idx]['respuestas']):
            with cols[i % 2]:
                with st.expander(f"Respuesta de {puntos} puntos"):
                    st.write(f"**{resp}**")

        st.divider()
        
        if st.button("🔄 Reiniciar Botón (Siguiente Ronda)"):
            estado_compartido["equipo_ganador"] = None
            estado_compartido["hora"] = None
            st.rerun()
        
        if st.button("➡️ Siguiente Pregunta"):
            if st.session_state.pregunta_actual < len(preguntas_db) - 1:
                st.session_state.pregunta_actual += 1
                estado_compartido["equipo_ganador"] = None
                st.rerun()
    else:
        st.warning("Acceso restringido. Solo el administrador puede ver las respuestas.")
