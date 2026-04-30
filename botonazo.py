import streamlit as st
import time

# Configuración de página
st.set_page_config(page_title="100 Mexicanos Dijeron - Dinámica", layout="wide")

# --- ESTILO CSS PERSONALIZADO ---
st.markdown("""
    <style>
    /* Fondo de la página */
    .stApp {
        background: linear-gradient(135deg, #2b0054 0%, #4b0082 50%, #000033 100%);
        color: white;
    }
    
    /* Título principal */
    .titulo-show {
        font-family: 'Arial Black', sans-serif;
        color: #ff00ff;
        text-shadow: 3px 3px #00ffff, 5px 5px #ff00ff;
        font-size: 50px;
        text-align: center;
        margin-bottom: 20px;
    }
    
    /* Tarjetas de respuestas */
    .stExpander {
        background-color: rgba(0, 255, 255, 0.1) !important;
        border: 2px solid #00ffff !important;
        border-radius: 10px !important;
    }
    
    /* Botones */
    div.stButton > button {
        background: linear-gradient(to right, #ff00ff, #8a2be2);
        color: white;
        border: none;
        border-radius: 20px;
        font-weight: bold;
        height: 3em;
        width: 100%;
        transition: 0.3s;
    }
    
    div.stButton > button:hover {
        transform: scale(1.02);
        border: 2px solid #00ffff;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
        background-color: transparent;
    }

    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #4b0082;
        border-radius: 10px 10px 0px 0px;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# --- LÓGICA DE MEMORIA COMPARTIDA ---
@st.cache_resource
def obtener_estado_global():
    return {"equipo_ganador": None, "hora": None}

estado_compartido = obtener_estado_global()

if 'pregunta_actual' not in st.session_state:
    st.session_state.pregunta_actual = 0

# --- PREGUNTAS ---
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

# Título con estilo
st.markdown('<h1 class="titulo-show">100 MEXICANOS DIJERON</h1>', unsafe_allow_html=True)

tab1, tab2 = st.tabs(["🎮 PANEL DE JUGADORES", "⚙️ ADMINISTRADOR"])

with tab1:
    st.markdown("### ¡PREPARA EL DEDO!")
    nombre_equipo = st.text_input("Nombre de tu equipo:", key="equipo_input")
    
    if st.button("¡BOTONAZO!", use_container_width=True):
        if not nombre_equipo:
            st.error("¡Escribe el nombre de tu equipo primero!")
        elif estado_compartido["equipo_ganador"] is None:
            estado_compartido["equipo_ganador"] = nombre_equipo
            estado_compartido["hora"] = time.time()
            st.balloons()
        
    if estado_compartido["equipo_ganador"]:
        st.markdown(f"""
            <div style="background-color:#ff00ff; padding:20px; border-radius:15px; text-align:center; border: 4px solid #00ffff;">
                <h2 style="color:white; margin:0;">🚨 TURNO DE: {estado_compartido['equipo_ganador'].upper()} 🚨</h2>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Esperando el primer botonazo del tablero...")

with tab2:
    st.header("Consola de Producción")
    password = st.text_input("Clave de Admin:", type="password")
    
    if password == "1234":
        idx = st.session_state.pregunta_actual
        st.subheader(f"Pregunta {idx + 1}")
        st.markdown(f"### {preguntas_db[idx]['pregunta']}")
        
        cols = st.columns(2)
        for i, (resp, puntos) in enumerate(preguntas_db[idx]['respuestas']):
            with cols[i % 2]:
                with st.expander(f"REVELAR ({puntos} pts)"):
                    st.write(f"### {resp}")

        st.divider()
        if st.button("🔄 REINICIAR BOTÓN"):
            estado_compartido["equipo_ganador"] = None
            st.rerun()
        
        if st.button("➡️ SIGUIENTE PREGUNTA"):
            if st.session_state.pregunta_actual < len(preguntas_db) - 1:
                st.session_state.pregunta_actual += 1
                estado_compartido["equipo_ganador"] = None
                st.rerun()
    else:
        st.warning("Introduce la clave para ver las respuestas y controlar el tablero.")
