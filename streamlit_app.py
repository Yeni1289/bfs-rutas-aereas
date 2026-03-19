import streamlit as st

from rutas_vuelos_bfs import CONEXIONES_VUELOS, obtener_ciudades, obtener_ruta_mas_corta


st.set_page_config(
    page_title="Buscador de Rutas Aereas BFS",
    page_icon="✈️",
    layout="wide",
)


def aplicar_estilos():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(circle at top left,  rgba(255, 206, 84, 0.22), transparent 30%),
                radial-gradient(circle at top right, rgba(14, 165, 233, 0.18), transparent 30%),
                radial-gradient(circle at bottom center, rgba(16, 185, 129, 0.10), transparent 45%),
                linear-gradient(160deg, #fff9f0 0%, #f0f9ff 50%, #ecfdf5 100%);
        }

        .hero {
            padding: 2.5rem 3rem;
            border-radius: 28px;
            background: linear-gradient(135deg, #0a2540 0%, #0e7490 65%, #0f766e 100%);
            color: #ffffff;
            box-shadow: 0 28px 65px rgba(10, 37, 64, 0.30);
            border: 1px solid rgba(255, 255, 255, 0.12);
            margin-bottom: 1.6rem;
            position: relative;
            overflow: hidden;
        }

        .hero::before {
            content: '';
            position: absolute;
            inset: 0;
            background: radial-gradient(circle at 80% 50%, rgba(255,255,255,0.07) 0%, transparent 60%);
        }

        .hero h1 {
            font-size: 2.7rem;
            margin: 0 0 0.55rem 0;
            letter-spacing: -0.04em;
            position: relative;
        }

        .hero p {
            font-size: 1.08rem;
            margin: 0;
            color: rgba(255,255,255,0.82);
            position: relative;
        }

        .hero-badge {
            display: inline-block;
            background: rgba(255,255,255,0.15);
            border: 1px solid rgba(255,255,255,0.22);
            color: #fff;
            font-size: 0.82rem;
            font-weight: 600;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            letter-spacing: 0.05em;
            margin-bottom: 0.8rem;
            position: relative;
        }

        .card {
            background: rgba(255, 255, 255, 0.84);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(15, 23, 42, 0.07);
            border-radius: 24px;
            padding: 1.6rem;
            box-shadow: 0 18px 50px rgba(15, 23, 42, 0.09);
        }

        .route-chip {
            display: inline-block;
            background: linear-gradient(135deg, #0f766e, #0891b2);
            color: white;
            padding: 0.6rem 1.1rem;
            border-radius: 999px;
            margin: 0.3rem 0.35rem 0.3rem 0;
            font-weight: 600;
            font-size: 0.95rem;
            box-shadow: 0 6px 18px rgba(8, 145, 178, 0.22);
            transition: transform 0.18s ease, box-shadow 0.18s ease;
        }

        .route-chip:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 28px rgba(8, 145, 178, 0.38);
        }

        .step-box {
            padding: 0.85rem 1.1rem;
            margin-bottom: 0.6rem;
            background: rgba(255,255,255,0.78);
            border-radius: 0 18px 18px 0;
            border-left: 5px solid #f59e0b;
            font-size: 0.97rem;
        }

        .step-origen  { border-left-color: #10b981; background: rgba(236,253,245,0.82); }
        .step-escala  { border-left-color: #f59e0b; background: rgba(255,251,235,0.82); }
        .step-destino { border-left-color: #0ea5e9; background: rgba(240,249,255,0.82); }

        .network-header {
            font-size: 1.08rem;
            font-weight: 700;
            color: #0f172a;
            margin: 0.6rem 0 0.75rem 0;
        }

        .bfs-item {
            display: flex;
            align-items: flex-start;
            gap: 0.65rem;
            padding: 0.65rem 0.9rem;
            background: rgba(255,255,255,0.68);
            border-radius: 14px;
            margin-bottom: 0.5rem;
            font-size: 0.96rem;
            color: #1e293b;
        }

        div[data-testid="stMetric"] {
            background: rgba(255,255,255,0.78);
            border: 1px solid rgba(15, 23, 42, 0.07);
            padding: 1rem;
            border-radius: 18px;
            box-shadow: 0 10px 28px rgba(15, 23, 42, 0.07);
        }

        .footer-note {
            text-align: center;
            color: #94a3b8;
            font-size: 0.88rem;
            margin-top: 1.8rem;
            letter-spacing: 0.04em;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def mostrar_resumen(ruta):
    escalas = max(len(ruta) - 2, 0)
    col1, col2, col3 = st.columns(3)
    col1.metric("Ciudades recorridas", len(ruta))
    col2.metric("Escalas", escalas)
    col3.metric("Algoritmo", "BFS")


def mostrar_ruta(ruta):
    st.subheader("Ruta encontrada")
    chips = "".join(f"<span class='route-chip'>{ciudad}</span>" for ciudad in ruta)
    st.markdown(chips, unsafe_allow_html=True)

    st.subheader("Recorrido paso a paso")
    for indice, ciudad in enumerate(ruta, start=1):
        if indice == 1:
            icono, etiqueta, clase = "🛫", "Origen", "step-origen"
        elif indice == len(ruta):
            icono, etiqueta, clase = "🛬", "Destino final", "step-destino"
        else:
            icono, etiqueta, clase = "🔄", f"Escala {indice - 1}", "step-escala"
        st.markdown(
            f"<div class='step-box {clase}'><strong>{icono} {ciudad}</strong>&nbsp; <span style='color:#64748b;font-size:0.88rem'>— {etiqueta}</span></div>",
            unsafe_allow_html=True,
        )


def mostrar_red():
    st.markdown("<p class='network-header'>🔗 Conexiones de vuelo disponibles</p>", unsafe_allow_html=True)
    filas = []
    for ciudad, destinos in sorted(CONEXIONES_VUELOS.items()):
        filas.append({
            "Ciudad": ciudad,
            "Conecta con": ", ".join(sorted(destinos)),
            "Total de conexiones": len(destinos),
        })
    st.dataframe(filas, width="stretch", hide_index=True)


def main():
    aplicar_estilos()
    st.markdown(
        """
        <div class="hero">
            <div class="hero-badge">ALGORITMO BFS</div>
            <h1>✈️ Buscador de Rutas Aéreas</h1>
            <p>Encuentra la ruta con <strong>menos escalas</strong> entre ciudades de México usando <strong>Búsqueda en Amplitud (BFS)</strong>.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    ciudades = obtener_ciudades()

    if "resultado_busqueda" not in st.session_state:
        ruta_demo = obtener_ruta_mas_corta("Jiloyork", "Zacatecas")
        st.session_state.resultado_busqueda = {
            "tipo": "info",
            "mensaje": "Ejemplo inicial cargado. Elige ciudades y presiona el boton para calcular.",
            "ruta": ruta_demo,
            "origen": "Jiloyork",
            "destino": "Zacatecas",
        }

    izquierda, derecha = st.columns([1.1, 0.9], gap="large")

    with izquierda:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Configura tu vuelo")
        origen = st.selectbox("Ciudad de origen", ciudades, index=ciudades.index("Jiloyork"))
        destino = st.selectbox("Ciudad de destino", ciudades, index=ciudades.index("Zacatecas"))
        buscar = st.button("Buscar ruta mas corta", width="stretch", type="primary")

        if buscar:
            try:
                ruta = obtener_ruta_mas_corta(origen, destino)
                if origen == destino:
                    st.session_state.resultado_busqueda = {
                        "tipo": "info",
                        "mensaje": "Origen y destino son la misma ciudad. No necesitas escalas.",
                        "ruta": ruta,
                        "origen": origen,
                        "destino": destino,
                    }
                elif ruta:
                    st.session_state.resultado_busqueda = {
                        "tipo": "success",
                        "mensaje": "Ruta encontrada correctamente.",
                        "ruta": ruta,
                        "origen": origen,
                        "destino": destino,
                    }
                else:
                    st.session_state.resultado_busqueda = {
                        "tipo": "error",
                        "mensaje": "No existe una ruta disponible entre esas ciudades.",
                        "ruta": [],
                        "origen": origen,
                        "destino": destino,
                    }
            except ValueError as error:
                st.session_state.resultado_busqueda = {
                    "tipo": "error",
                    "mensaje": str(error),
                    "ruta": [],
                    "origen": origen,
                    "destino": destino,
                }

        resultado = st.session_state.resultado_busqueda
        st.caption(f"Ultima consulta: {resultado['origen']} -> {resultado['destino']}")
        if resultado["tipo"] == "success":
            st.success(resultado["mensaje"])
        elif resultado["tipo"] == "error":
            st.error(resultado["mensaje"])
        else:
            st.info(resultado["mensaje"])

        if resultado["ruta"]:
            mostrar_resumen(resultado["ruta"])
            mostrar_ruta(resultado["ruta"])
        st.markdown("</div>", unsafe_allow_html=True)

    with derecha:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<h3 style='font-size:1.2rem;font-weight:700;margin-bottom:0.8rem;color:#0f172a'>¿Cómo funciona BFS?</h3>", unsafe_allow_html=True)
        st.markdown("""
            <div class='bfs-item'>🔍 <span>Explora los vecinos más cercanos al origen antes de avanzar más lejos.</span></div>
            <div class='bfs-item'>⚡ <span>Garantiza la ruta con el <strong>menor número de escalas</strong>.</span></div>
            <div class='bfs-item'>✅ <span>Cada ciudad se visita <strong>una sola vez</strong> para evitar ciclos.</span></div>
            <div class='bfs-item'>📋 <span>Una frontera (cola) guarda los próximos destinos por explorar.</span></div>
            <div class='bfs-item'>🏁 <span>Al llegar al destino, se reconstruye el camino desde el origen.</span></div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        mostrar_red()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        "<p class='footer-note'>✈️ &nbsp; Lenguaje y Autómatas II &nbsp;·&nbsp; Algoritmo BFS &nbsp;·&nbsp; Búsqueda en Amplitud</p>",
        unsafe_allow_html=True,
    )


main()