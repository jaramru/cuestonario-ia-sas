import streamlit as st
import textwrap, datetime, urllib.parse as ul
from pathlib import Path

st.set_page_config(page_title="Cuestionario IA Sanidad (SAS)", page_icon="🧠", layout="centered")

# ==========
# LOGOTIPO
# ==========
DEFAULT_LOGO_PATH = Path("logo.png")

def render_header():
    col_logo, col_title = st.columns([1, 4], vertical_alignment="center")
    with col_logo:
        if DEFAULT_LOGO_PATH.exists():
            st.image(str(DEFAULT_LOGO_PATH), use_container_width=True)
        else:
            st.markdown("### 🧩")
    with col_title:
        st.title("Cuestionario IA Generativa aplicada a Sanidad (SAS)")
        st.caption("4 opciones por pregunta · resultados con soluciones · descarga y envío al profesor")

# ----------
# CONTENIDOS (16 preguntas)
# ----------
COURSE_SOURCES = {
    "Presentación / U.D.": "Presentación del curso y unidades didácticas",
    "Build (AI Studio)": "Práctica guiada de Build (AI Studio)",
    "Perplexity": "Práctica Perplexity (Spaces)",
    "Normativa + NotebookLM": "Análisis normativo con IA",
    "NUHSA": "Manual de ayuda NUHSA / Procedimiento anonimización",
    "Flujogramas": "Guía PlantUML / Flujogramas",
    "Agentes GPT": "Ejemplos de Agentes (GPT personalizados)",
    "Proyectos": "Ejemplos de Proyectos (informes mensuales)",
    "Prompts Éticos": "Práctica guiada – prompts éticos/funcionales",
}

QUIZ = [
    {
        "q": "¿Cuál es el objetivo principal del curso para directivos y mandos intermedios del SAS?",
        "opts": [
            "Aprender a programar modelos desde cero en Python.",
            "Capacitar para aplicar IA generativa de forma estratégica, ética y eficiente en la toma de decisiones.",
            "Sustituir todos los informes por resúmenes automáticos.",
            "Implantar un único agente que resuelva cualquier proceso del hospital."
        ],
        "ans": 1,
        "why": "Uso estratégico, ético y eficiente de IA generativa en procesos y decisiones.",
        "src": "Presentación / U.D."
    },
    {
        "q": "¿Qué NO es un componente esencial de un buen prompt?",
        "opts": [
            "Instrucción clara.",
            "Contexto relevante.",
            "Restricciones o formato de salida.",
            "Número de páginas del manual del usuario."
        ],
        "ans": 3,
        "why": "Lo esencial: instrucción, contexto, restricciones/formatos y ejemplos.",
        "src": "Presentación / U.D."
    },
    {
        "q": "Según la práctica de prompts éticos, ¿qué petición debe evitarse?",
        "opts": [
            "Generar agenda mensual por áreas y responsables.",
            "Resumir decisiones clave de un acta.",
            "Crear un ranking del personal con más errores.",
            "Elaborar informe mensual de actividad con KPIs."
        ],
        "ans": 2,
        "why": "Rankings de errores y decisiones laborales sensibles se desaconsejan.",
        "src": "Prompts Éticos"
    },
    {
        "q": "En Google AI Studio (Build), ¿qué define el rol y la salida del agente?",
        "opts": [
            "El nombre del proyecto.",
            "Las System Instructions (prompt base).",
            "La pestaña de Deploy.",
            "El historial del chat del alumno."
        ],
        "ans": 1,
        "why": "Las System Instructions fijan rol, estilo y estructura de salida.",
        "src": "Build (AI Studio)"
    },
    {
        "q": "En un Space de Perplexity, ¿qué ventaja aporta el campo Instructions?",
        "opts": [
            "Acelera la GPU del navegador.",
            "Guía permanente del tono y priorización de fuentes en cada consulta.",
            "Traduce automáticamente al inglés.",
            "Evita citar fuentes externas."
        ],
        "ans": 1,
        "why": "Instructions actúa como prompt maestro persistente.",
        "src": "Perplexity"
    },
    {
        "q": "Al anonimizar NUHSA, ¿qué pares se deben conservar para poder reidentificar?",
        "opts": [
            "Código ↔ Fecha de alta.",
            "Código ↔ Nº de historia en papel.",
            "NUHSA real ↔ Código asignado (MapaNUHSA).",
            "DNI ↔ Dirección postal."
        ],
        "ans": 2,
        "why": "El MapaNUHSA mantiene la correspondencia NUHSA↔Código.",
        "src": "NUHSA"
    },
    {
        "q": "Para crear un flujograma con PlantUML, ¿qué estructura básica se recomienda?",
        "opts": [
            "@startuml ... @enduml con start/stop y conectores lógicos (if/else/while).",
            "@startflow ... @endflow con begin/end.",
            "@umlstart ... @umlend con begin/end.",
            "@flowchart ... @endchart con open/close."
        ],
        "ans": 0,
        "why": "PlantUML usa @startuml/@enduml y bloques start/stop.",
        "src": "Flujogramas"
    },
    {
        "q": "¿Qué diferencia clave hay entre Chat puntual y Proyecto (en ChatGPT) para informes mensuales?",
        "opts": [
            "El proyecto no permite subir archivos.",
            "En Proyecto se mantiene trazabilidad, versiones y homogeneidad mes a mes.",
            "En Chat puntual se guardan todas las versiones automáticamente.",
            "El Proyecto impide usar plantillas."
        ],
        "ans": 1,
        "why": "Proyecto conserva histórico y reglas consistentes.",
        "src": "Proyectos"
    },
    {
        "q": "En un Agente GPT ‘Redactor SAS’, ¿qué es imprescindible fijar?",
        "opts": [
            "Tono formal, estructura estándar y cumplimiento RGPD.",
            "Modo oscuro y tipografía específica.",
            "Conexión directa al ERP económico.",
            "Un único Excel como conocimiento."
        ],
        "ans": 0,
        "why": "Tono + estructura + RGPD by design.",
        "src": "Agentes GPT"
    },
    {
        "q": "Para analizar normativa con NotebookLM/Gemini, ¿cuál es el flujo recomendado?",
        "opts": [
            "Subir documentos → resumen ejecutivo → riesgos/ambigüedades → checklist SAS.",
            "Pedir un tuit → exportar a PDF → compartir.",
            "Generar KPIs financieros → crear dashboard.",
            "Traducir al inglés y cerrar."
        ],
        "ans": 0,
        "why": "Ese es el flujo operativo recomendado.",
        "src": "Normativa + NotebookLM"
    },
    {
        "q": "En la práctica ‘Caso Misterioso’ (Build), ¿qué entregable se espera?",
        "opts": [
            "Código fuente del modelo.",
            "Mini-informe con decisión, justificación y riesgos.",
            "Un vídeo de 30 minutos.",
            "Sólo un gráfico DAFO."
        ],
        "ans": 1,
        "why": "Se pide mini-informe de decisión con riesgos.",
        "src": "Build (AI Studio)"
    },
    {
        "q": "En Machine Learning supervisado (presentación), ¿qué característica lo define?",
        "opts": [
            "Aprende sin etiquetas.",
            "Aprende con recompensas/penalizaciones.",
            "Usa pocos datos etiquetados y muchos sin etiquetar.",
            "Aprende a partir de datos etiquetados (entrada-salida)."
        ],
        "ans": 3,
        "why": "Supervisado = ejemplos etiquetados entrada–salida.",
        "src": "Presentación / U.D."
    },
    {
        "q": "Según la guía ética, ¿qué solicitud es problemática para la IA en RRHH?",
        "opts": [
            "Borrador de agenda de reuniones.",
            "Justificar la no renovación de un contrato.",
            "Resumen ejecutivo de un acta.",
            "Checklists de un procedimiento."
        ],
        "ans": 1,
        "why": "Decisiones laborales unilaterales con IA: caso sensible.",
        "src": "Prompts Éticos"
    },
    {
        "q": "En Build, ¿qué fuentes pueden añadirse para mejorar el agente decisor?",
        "opts": [
            "PDF/Word oficiales (BOJA, planes, memorias) y URLs fiables.",
            "Sólo archivos .csv.",
            "Únicamente correos electrónicos.",
            "Imágenes sin texto."
        ],
        "ans": 0,
        "why": "Docs oficiales y URLs institucionales anclan el análisis.",
        "src": "Build (AI Studio)"
    },
    {
        "q": "Checklist NUHSA (salida): ¿qué verificación de formato se recomienda?",
        "opts": [
            "Forzar todo a texto.",
            "Fechas exportadas en yyyy-mm-dd.",
            "Eliminar las columnas de fecha.",
            "Cifrar con contraseña cada celda."
        ],
        "ans": 1,
        "why": "Controlar formato fecha yyyy-mm-dd en exportación.",
        "src": "NUHSA"
    },
    {
        "q": "En Perplexity Spaces, además de Instructions, ¿qué añade valor para decisiones?",
        "opts": [
            "Subir documentos y añadir URLs oficiales como base de conocimiento.",
            "Cambiar el tema visual.",
            "Desactivar las citas.",
            "Limitar las respuestas a 140 caracteres."
        ],
        "ans": 0,
        "why": "Docs internos + URLs oficiales + citas = decisiones sólidas.",
        "src": "Perplexity"
    },
]

# ----------
# ESTADO Y TEMPORIZADOR
# ----------
def init_state():
    if "current" not in st.session_state:
        st.session_state.current = 0
    if "responses" not in st.session_state:
        st.session_state.responses = [None] * len(QUIZ)
    if "show_results" not in st.session_state:
        st.session_state.show_results = False
    # temporizador
    if "start_time" not in st.session_state:
        st.session_state.start_time = None
    if "last_tick" not in st.session_state:
        st.session_state.last_tick = None
    if "times_sec" not in st.session_state:
        st.session_state.times_sec = [0.0] * len(QUIZ)

def reset_quiz():
    st.session_state.current = 0
    st.session_state.responses = [None] * len(QUIZ)
    st.session_state.show_results = False
    st.session_state.start_time = None
    st.session_state.last_tick = None
    st.session_state.times_sec = [0.0] * len(QUIZ)

def now():
    return datetime.datetime.now()

def fmt_secs(s: float) -> str:
    s = int(s)
    m, ss = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{ss:02d}"

def accumulate_current_time():
    """Suma tiempo a la pregunta actual y reinicia last_tick."""
    qidx = st.session_state.current
    if st.session_state.last_tick is not None:
        delta = (now() - st.session_state.last_tick).total_seconds()
        st.session_state.times_sec[qidx] += max(0.0, delta)
    st.session_state.last_tick = now()

def total_elapsed_safe() -> float:
    """Segundos totales sin fallar si last_tick es None."""
    base = sum(st.session_state.times_sec)
    if not st.session_state.get("show_results", False) and st.session_state.get("last_tick") is not None:
        base += max(0.0, (now() - st.session_state.last_tick).total_seconds())
    return base

def build_report(name, email, score, total, details):
    dt = now().strftime("%Y-%m-%d %H:%M")
    total_time = fmt_secs(sum(st.session_state.times_sec))
    lines = [
        "# Informe de evaluación – Curso IA Generativa (SAS)",
        f"Fecha: {dt}",
        f"Alumno/a: {name or '-'}",
        f"Email: {email or '-'}",
        "",
        f"Resultado: {score}/{total} ({round(100*score/total)}%)",
        f"Tiempo total: {total_time}",
        "",
        "## Detalle por pregunta",
    ]
    for i, det in enumerate(details, 1):
        t = fmt_secs(st.session_state.times_sec[i-1])
        lines.append(f"{det}\n  _Tiempo en pregunta: {t}_")
    return "\n".join(lines)

# ----------
# UI
# ----------
init_state()

with st.sidebar:
    if DEFAULT_LOGO_PATH.exists():
        st.image(str(DEFAULT_LOGO_PATH), caption="Logo", use_container_width=True)
    st.button("🔄 Reiniciar cuestionario", on_click=reset_quiz)

render_header()
st.divider()

# Datos alumno (OBLIGATORIOS)
colA, colB = st.columns([3,1])
with colA:
    student_name = st.text_input("**Nombre y apellidos (obligatorio)**")
    student_email = st.text_input("Email (opcional, para incluir en el informe)")
with colB:
    st.button("🧹 Limpiar respuestas", on_click=reset_quiz)

if not student_name.strip():
    st.warning("Por favor, introduce **Nombre y apellidos** para comenzar el cuestionario.")
    st.stop()

# Inicia temporizador global la primera vez
if st.session_state.start_time is None:
    st.session_state.start_time = now()
    st.session_state.last_tick = now()

# Progreso + tiempo (a prueba de None)
answered = sum(1 for r in st.session_state.responses if r is not None)
st.progress(answered/len(QUIZ), text=f"Progreso: {answered}/{len(QUIZ)}")
st.caption(f"⏱️ Tiempo transcurrido: **{fmt_secs(total_elapsed_safe())}**")

st.divider()

# CUESTIONARIO
if not st.session_state.show_results:
    qidx = st.session_state.current
    q = QUIZ[qidx]
    st.subheader(f"Pregunta {qidx+1} de {len(QUIZ)}")
    st.markdown(f"**{q['q']}**")

    pre_index = st.session_state.responses[qidx]
    choice = st.radio(
        "Selecciona una opción:",
        [f"A) {q['opts'][0]}", f"B) {q['opts'][1]}", f"C) {q['opts'][2]}", f"D) {q['opts'][3]}"],
        index=(pre_index if pre_index is not None else None),
        label_visibility="collapsed",
        key=f"radio_{qidx}"
    )
    sel = None if not choice else ["A","B","C","D"].index(choice[0])
    if sel is not None:
        st.session_state.responses[qidx] = sel

    c1, c2 = st.columns(2)
    with c1:
        if st.button("⬅️ Anterior", disabled=(qidx==0)):
            accumulate_current_time()
            st.session_state.current -= 1
            st.rerun()
    with c2:
        next_disabled = (st.session_state.responses[qidx] is None)
        next_label = "Siguiente ➡️" if qidx < len(QUIZ)-1 else "Finalizar ✅"
        if st.button(next_label, disabled=next_disabled, key=f"next_{qidx}"):
            accumulate_current_time()
            if qidx < len(QUIZ)-1:
                st.session_state.current += 1
            else:
                st.session_state.show_results = True
            st.rerun()

else:
    # Consolidar último tramo y anular last_tick antes de mostrar cualquier cabecera
    if st.session_state.last_tick is not None:
        st.session_state.times_sec[st.session_state.current] += max(
            0.0, (now() - st.session_state.last_tick).total_seconds()
        )
        st.session_state.last_tick = None

    # Calcular resultado
    score = 0
    details_md = []
    for i, q in enumerate(QUIZ):
        correct = q["ans"]
        user_sel = st.session_state.responses[i]
        ok = (user_sel == correct)
        if ok:
            score += 1
        letter = "ABCD"[user_sel] if user_sel is not None else "-"
        cl = "✅" if ok else "❌"
        explain = textwrap.fill(q["why"], 100)
        src = q["src"]
        details_md.append(f"- **P{i+1}** {cl} · Tu respuesta: {letter} · Correcta: {'ABCD'[correct]}  \n  {explain}  \n  _Fuente: {src}_")

    total_time_txt = fmt_secs(sum(st.session_state.times_sec))
    st.success(f"Resultado: {score} / {len(QUIZ)}  ·  {round(100*score/len(QUIZ))}%  ·  ⏱️ {total_time_txt}")

    with st.expander("Ver soluciones y explicación"):
        for i, line in enumerate(details_md, 1):
            t = fmt_secs(st.session_state.times_sec[i-1])
            st.markdown(f"**Pregunta {i}**  ·  ⏱️ {t}")
            st.markdown(details_md[i-1])
            st.markdown("---")

    # Informe y envío
    report_text = build_report(student_name, student_email, score, len(QUIZ), details_md)

    st.subheader("⬇️ Descargar informe")
    st.download_button("Descargar informe (.txt)", report_text, "informe_cuestionario_IA_SAS.txt", "text/plain")

    st.subheader("✉️ Enviar al profesor")
    prof_email = st.text_input("Email del profesor", value="juan.ramirez.ruiz.sspa@juntadeandalucia.es")
    subject = f"Resultado cuestionario IA (SAS) – {student_name or 'Alumno'}"
    mailto = f"mailto:{ul.quote(prof_email)}?subject={ul.quote(subject)}&body={ul.quote(report_text)}"
    st.markdown(f"[📨 Abrir tu correo para enviar el informe]({mailto})")

    st.divider()
    if st.button("🔁 Volver a intentar"):
        reset_quiz()
        st.rerun()
