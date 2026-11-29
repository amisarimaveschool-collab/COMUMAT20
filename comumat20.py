
import streamlit as st
import pandas as pd
import os
from datetime import datetime

# ==========================================
# COMUMAT20
# Plataforma de evaluación y seguimiento
# ==========================================

st.set_page_config(
    page_title="COMUMAT20",
    page_icon="📚",
    layout="wide"
)

ARCHIVO = "comumat20_registros.csv"

st.title("📚 COMUMAT20")
st.caption("Aprender, demostrar y mejorar.")
st.markdown(
    "### Plataforma digital para el diagnóstico, "
    "evaluación auténtica y seguimiento de aprendizajes."
)

# ==========================================
# FUNCIONES
# ==========================================

def cargar_registros():
    if os.path.exists(ARCHIVO):
        try:
            return pd.read_csv(ARCHIVO)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()

def guardar_registro(registro):
    df_nuevo = pd.DataFrame([registro])

    if os.path.exists(ARCHIVO):
        df_existente = cargar_registros()
        df_final = pd.concat(
            [df_existente, df_nuevo],
            ignore_index=True
        )
    else:
        df_final = df_nuevo

    df_final.to_csv(ARCHIVO, index=False)
    return True

# ==========================================
# NAVEGACIÓN
# ==========================================

opcion = st.sidebar.radio(
    "Navegación",
    [
        "📝 Evaluación del estudiante",
        "📊 Panel docente"
    ]
)

# ==========================================
# EVALUACIÓN
# ==========================================

if opcion == "📝 Evaluación del estudiante":

    st.header("📝 Evaluación diagnóstica")

    with st.form("formulario_evaluacion"):

        nombre = st.text_input("Nombre del estudiante")
        grado = st.selectbox(
            "Grado",
            ["4.º primaria", "5.º primaria", "6.º primaria",
             "1.º secundaria", "2.º secundaria",
             "3.º secundaria", "4.º secundaria",
             "5.º secundaria"]
        )
        seccion = st.text_input("Sección")

        st.divider()
        st.subheader("📖 Comunicación")

        st.markdown(
            """
            **Lectura breve**

            La evaluación formativa permite que los docentes
            identifiquen los avances y dificultades de sus estudiantes.
            Su propósito no es solamente asignar una calificación,
            sino ofrecer oportunidades para mejorar los aprendizajes.
            """
        )

        c1 = st.radio(
            "1. ¿Cuál es el propósito principal de la evaluación formativa?",
            [
                "Asignar únicamente una calificación",
                "Identificar avances y dificultades",
                "Comparar a todos los estudiantes",
                "Evitar las actividades de aprendizaje"
            ],
            index=None
        )

        c2 = st.radio(
            "2. ¿Qué permite identificar la evaluación?",
            [
                "Solamente la asistencia",
                "Únicamente el comportamiento",
                "Avances y dificultades de aprendizaje",
                "El número de libros"
            ],
            index=None
        )

        c3 = st.radio(
            "3. ¿Qué acción favorece la mejora del aprendizaje?",
            [
                "Ignorar los errores",
                "Evitar retroalimentar",
                "Repetir siempre la misma actividad",
                "Utilizar la retroalimentación"
            ],
            index=None
        )

        c4 = st.radio(
            "4. ¿Cuál es una finalidad de la retroalimentación?",
            [
                "Orientar la mejora del estudiante",
                "Eliminar las evaluaciones",
                "Reducir la participación",
                "Reemplazar al docente"
            ],
            index=None
        )

        st.divider()
        st.subheader("📷 Evidencia de Comunicación")

        foto_com = st.file_uploader(
            "Sube una fotografía de tu trabajo (opcional)",
            type=["jpg", "jpeg", "png"],
            key="foto_com"
        )

        audio_com = st.audio_input(
            "Graba una explicación oral (opcional)",
            key="audio_com"
        )

        st.divider()
        st.subheader("🔢 Matemática")

        m1 = st.radio(
            "5. ¿Cuánto es 8 × 7?",
            ["54", "56", "64", "48"],
            index=None
        )

        m2 = st.radio(
            "6. Una mochila cuesta S/ 150 y tiene un descuento "
            "del 20 %. ¿Cuánto se descontará?",
            ["S/ 20", "S/ 25", "S/ 30", "S/ 40"],
            index=None
        )

        st.divider()
        st.subheader("📷 Evidencia de Matemática")

        foto_mat = st.file_uploader(
            "Sube una fotografía de tu procedimiento (opcional)",
            type=["jpg", "jpeg", "png"],
            key="foto_mat"
        )

        audio_mat = st.audio_input(
            "Explica brevemente tu procedimiento (opcional)",
            key="audio_mat"
        )

        enviar = st.form_submit_button(
            "Enviar evaluación",
            type="primary",
            use_container_width=True
        )

    if enviar:

        if not nombre.strip() or not seccion.strip():
            st.error("Completa tu nombre y sección.")

        elif None in [c1, c2, c3, c4, m1, m2]:
            st.error("Responde todas las preguntas.")

        else:

            puntaje_com = 0

            if c1 == "Identificar avances y dificultades":
                puntaje_com += 1

            if c2 == "Avances y dificultades de aprendizaje":
                puntaje_com += 1

            if c3 == "Utilizar la retroalimentación":
                puntaje_com += 1

            if c4 == "Orientar la mejora del estudiante":
                puntaje_com += 1

            puntaje_mat = 0

            if m1 == "56":
                puntaje_mat += 1

            if m2 == "S/ 30":
                puntaje_mat += 1

            registro = {
                "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Estudiante": nombre.strip(),
                "Grado": grado,
                "Sección": seccion.strip(),
                "Comunicación": puntaje_com,
                "Matemática": puntaje_mat,
                "Foto_Comunicación": "Sí" if foto_com else "No",
                "Audio_Comunicación": "Sí" if audio_com else "No",
                "Foto_Matemática": "Sí" if foto_mat else "No",
                "Audio_Matemática": "Sí" if audio_mat else "No"
            }

            guardar_registro(registro)

            st.success("¡Evaluación registrada!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Comunicación",
                    f"{puntaje_com}/4"
                )

            with col2:
                st.metric(
                    "Matemática",
                    f"{puntaje_mat}/2"
                )

            st.info(
                "Tus respuestas han sido registradas. "
                "El docente podrá consultar los resultados "
                "en el panel de seguimiento."
            )

# ==========================================
# DASHBOARD DOCENTE
# ==========================================

elif opcion == "📊 Panel docente":

    st.header("📊 Panel de seguimiento docente")

    df = cargar_registros()

    if df.empty:

        st.warning(
            "Todavía no hay evaluaciones registradas. "
            "Completa una evaluación para visualizar resultados."
        )

    else:

        st.subheader("Filtros")

        col1, col2 = st.columns(2)

        with col1:
            grados = ["Todos"] + sorted(
                df["Grado"].dropna().unique().tolist()
            )
            filtro_grado = st.selectbox(
                "Grado",
                grados
            )

        with col2:
            secciones = ["Todas"] + sorted(
                df["Sección"].dropna().unique().tolist()
            )
            filtro_seccion = st.selectbox(
                "Sección",
                secciones
            )

        df_filtrado = df.copy()

        if filtro_grado != "Todos":
            df_filtrado = df_filtrado[
                df_filtrado["Grado"] == filtro_grado
            ]

        if filtro_seccion != "Todas":
            df_filtrado = df_filtrado[
                df_filtrado["Sección"] == filtro_seccion
            ]

        total = len(df_filtrado)

        promedio_com = (
            df_filtrado["Comunicación"].mean()
            if total > 0 else 0
        )

        promedio_mat = (
            df_filtrado["Matemática"].mean()
            if total > 0 else 0
        )

        apoyo_com = len(
            df_filtrado[df_filtrado["Comunicación"] <= 1]
        )

        apoyo_mat = len(
            df_filtrado[df_filtrado["Matemática"] == 0]
        )

        st.divider()

        # Indicadores

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Estudiantes evaluados",
            total
        )

        col2.metric(
            "Promedio Comunicación",
            f"{promedio_com:.2f}/4"
        )

        col3.metric(
            "Promedio Matemática",
            f"{promedio_mat:.2f}/2"
        )

        col4.metric(
            "Estudiantes con alerta en Comunicación",
            apoyo_com
        )

        st.divider()

        # Gráficos

        st.subheader("Resultados por área")

        grafico = pd.DataFrame({
            "Área": ["Comunicación", "Matemática"],
            "Promedio porcentual": [
                (promedio_com / 4) * 100,
                (promedio_mat / 2) * 100
            ]
        })

        st.bar_chart(
            grafico.set_index("Área")
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Comunicación")

            st.progress(
                min(int((promedio_com / 4) * 100), 100)
            )

            st.write(
                f"Logro promedio: "
                f"{(promedio_com / 4) * 100:.1f}%"
            )

        with col2:
            st.subheader("Matemática")

            st.progress(
                min(int((promedio_mat / 2) * 100), 100)
            )

            st.write(
                f"Logro promedio: "
                f"{(promedio_mat / 2) * 100:.1f}%"
            )

        st.divider()

        # Tabla

        st.subheader("📋 Registro de estudiantes")

        st.dataframe(
            df_filtrado,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Alertas

        st.subheader("⚠️ Seguimiento pedagógico")

        alertas = df_filtrado[
            (df_filtrado["Comunicación"] <= 1) |
            (df_filtrado["Matemática"] == 0)
        ]

        if alertas.empty:

            st.success(
                "No se identificaron alertas "
                "según los criterios de este prototipo."
            )

        else:

            st.warning(
                f"{len(alertas)} registro(s) presentan "
                "resultados que requieren revisión docente."
            )

            st.dataframe(
                alertas[
                    [
                        "Estudiante",
                        "Grado",
                        "Sección",
                        "Comunicación",
                        "Matemática"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # Descargar

        st.subheader("📥 Descargar resultados")

        csv_descarga = df_filtrado.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Descargar registros en CSV",
            data=csv_descarga,
            file_name="comumat20_resultados.csv",
            mime="text/csv"
        )

        st.caption(
            "COMUMAT20 | Panel de seguimiento "
            "de los aprendizajes"
        )
