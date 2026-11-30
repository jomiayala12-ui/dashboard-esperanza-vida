# =====================================================================
# DASHBOARD: Esperanza de vida en el mundo (2000-2015)
# Tarea 4 - Programación para el análisis de datos (UNAD)
# Basado en el EDA de la Tarea 3 (dataset Life Expectancy - WHO)
#
# CÓMO LEER ESTE ARCHIVO:
#   Streamlit ejecuta este archivo de ARRIBA hacia ABAJO cada vez que
#   el usuario mueve un filtro. Cada línea "st.algo(...)" dibuja algo
#   en la página. Lo que empieza con # es un comentario (no se ejecuta).
# =====================================================================

# ---------- 1. LIBRERÍAS (las "herramientas" que vamos a usar) ----------
import streamlit as st              # crea la página web
import pandas as pd                 # manipula tablas de datos
import matplotlib.pyplot as plt     # dibuja gráficos
import seaborn as sns               # gráficos más bonitos encima de matplotlib
from scipy import stats             # pruebas estadísticas (t-test)

# ---------- 2. CONFIGURACIÓN DE LA PÁGINA ----------
st.set_page_config(page_title="Esperanza de vida", layout="wide")
st.title("Esperanza de vida en el mundo (2000-2015)")
st.caption(
    "Dataset: Life Expectancy (WHO) · 193 países · datos de la Organización "
    "Mundial de la Salud y las Naciones Unidas"
)

# ---------- 3. CARGA DE DATOS ----------
# @st.cache_data guarda el resultado para no releer el archivo en cada clic.
@st.cache_data
def cargar_datos():
    df = pd.read_csv("Life_Expectancy_Data.csv")
    df.columns = df.columns.str.strip()   # quita espacios sobrantes en los nombres
    return df

df = cargar_datos()

# Nombres de columnas largos -> los guardamos en variables cortas
VIDA = "Life expectancy"
ESCOLARIDAD = "Schooling"

# Nombres en español para mostrar en pantalla y colores fijos por grupo
NOMBRE_ESTADO = {"Developed": "Desarrollado", "Developing": "En desarrollo"}
COLORES = {"Developed": "#1f77b4", "Developing": "#ff7f0e"}

# Copia de la tabla con el estado ya traducido, solo para los gráficos
df = df.assign(Estado=df["Status"].map(NOMBRE_ESTADO))
COLORES_ES = {NOMBRE_ESTADO[k]: v for k, v in COLORES.items()}

# ---------- 4. BARRA LATERAL CON FILTROS ----------
with st.sidebar:
    st.header("Filtros")

    # Filtro categórico (multiselect): elegir uno o varios tipos de país
    estados = st.multiselect(
        "Tipo de país",
        options=["Developed", "Developing"],
        default=["Developed", "Developing"],
        format_func=lambda x: NOMBRE_ESTADO[x],
    )

    # Filtro numérico (slider): rango de años
    anio_min, anio_max = st.slider(
        "Rango de años",
        min_value=int(df["Year"].min()),
        max_value=int(df["Year"].max()),
        value=(int(df["Year"].min()), int(df["Year"].max())),
    )

    st.caption("Todos los gráficos y cifras de las pestañas se actualizan con estos filtros.")

# Aplicamos los filtros: nos quedamos solo con las filas que cumplen
df_f = df[df["Status"].isin(estados) & df["Year"].between(anio_min, anio_max)]

# Si el usuario quita todos los filtros, avisamos y paramos la app
if df_f.empty:
    st.warning("No hay datos con los filtros elegidos. Ajusta la barra lateral.")
    st.stop()

# ---------- 5. SECCIONES (pestañas) ----------
tab1, tab2, tab3, tab4 = st.tabs(
    ["Exploración de datos", "Visualizaciones", "Validación estadística", "Hallazgos"]
)

# ===== PESTAÑA 1: EXPLORACIÓN =====
with tab1:
    st.subheader("Exploración de datos")

    # Métricas clave (cambian con los filtros)
    c1, c2, c3 = st.columns(3)
    c1.metric("Registros (país-año)", f"{len(df_f):,}")
    c2.metric("Esperanza de vida promedio", f"{df_f[VIDA].mean():.1f} años")
    c3.metric("Desviación estándar", f"{df_f[VIDA].std():.1f} años")
    st.caption(
        "Cada registro es un país en un año. La desviación estándar indica cuánto "
        "se alejan, en promedio, los países de ese promedio."
    )

    st.write("Tabla de datos filtrada (puedes ordenar haciendo clic en una columna):")
    st.dataframe(df_f.drop(columns="Estado"), width="stretch")

# ===== PESTAÑA 2: VISUALIZACIONES =====
# Son los gráficos de la Parte 3 de la Tarea 3, ahora conectados a los filtros.
with tab2:
    st.subheader("Visualizaciones")

    fila1_a, fila1_b = st.columns(2)

    # Gráfico 1: barras con la cantidad de registros por tipo de país
    with fila1_a:
        st.markdown("**1. Cuántos registros hay de cada tipo de país**")
        conteo = df_f["Estado"].value_counts()
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        sns.barplot(x=conteo.index, y=conteo.values, hue=conteo.index,
                    palette=COLORES_ES, legend=False, ax=ax1)
        for barras in ax1.containers:
            ax1.bar_label(barras)
        ax1.set_xlabel("Tipo de país")
        ax1.set_ylabel("Registros (país-año)")
        st.pyplot(fig1)

    # Gráfico 2: boxplot del PIB (detección de valores atípicos)
    with fila1_b:
        st.markdown("**2. PIB por habitante: la mayoría es bajo y unos pocos son muy altos**")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        sns.boxplot(data=df_f, x="GDP", color="skyblue", ax=ax2)
        ax2.set_xlabel("PIB (GDP, dólares)")
        ax2.set_yticks([])
        st.pyplot(fig2)

    fila2_a, fila2_b = st.columns(2)

    # Gráfico 3: dispersión escolaridad vs esperanza de vida
    with fila2_a:
        st.markdown("**3. Más años de estudio, más años de vida (en promedio)**")
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=df_f, x=ESCOLARIDAD, y=VIDA, hue="Estado",
                        palette=COLORES_ES, alpha=0.6, ax=ax3)
        ax3.set_xlabel("Años de escolaridad")
        ax3.set_ylabel("Esperanza de vida (años)")
        ax3.legend(title="Tipo de país")
        st.pyplot(fig3)

    # Gráfico 4: violín de la esperanza de vida por tipo de país
    with fila2_b:
        st.markdown("**4. Cómo se reparte la esperanza de vida en cada grupo**")
        fig4, ax4 = plt.subplots(figsize=(6, 4))
        sns.violinplot(data=df_f, x="Estado", y=VIDA, hue="Estado",
                       palette=COLORES_ES, inner="quartile", cut=0,
                       legend=False, ax=ax4)
        ax4.set_xlabel("Tipo de país")
        ax4.set_ylabel("Esperanza de vida (años)")
        st.pyplot(fig4)

    fila3_a, fila3_b = st.columns(2)

    # Gráfico 5: evolución en el tiempo, una línea por tipo de país
    with fila3_a:
        st.markdown("**5. Cómo ha cambiado la esperanza de vida con los años**")
        fig5, ax5 = plt.subplots(figsize=(6, 4))
        sns.lineplot(data=df_f, x="Year", y=VIDA, hue="Estado", palette=COLORES_ES,
                     marker="o", errorbar=None, ax=ax5)
        ax5.set_xlabel("Año")
        ax5.set_ylabel("Esperanza de vida promedio (años)")
        ax5.legend(title="Tipo de país")
        ax5.grid(alpha=0.25)
        st.pyplot(fig5)

    # Gráfico 6: combinado PIB + esperanza de vida + escolaridad + tipo de país
    with fila3_b:
        st.markdown("**6. Ingreso, escolaridad y esperanza de vida juntos**")
        d6 = df_f[["GDP", VIDA, ESCOLARIDAD, "Estado"]].dropna()
        fig6, ax6 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=d6, x="GDP", y=VIDA, hue="Estado", size=ESCOLARIDAD,
                        sizes=(15, 120), palette=COLORES_ES, alpha=0.6, ax=ax6)
        ax6.set_xlabel("PIB (GDP, dólares)")
        ax6.set_ylabel("Esperanza de vida (años)")
        ax6.legend(title="Tipo de país / escolaridad", fontsize=7,
                   bbox_to_anchor=(1.02, 1), loc="upper left")
        st.pyplot(fig6)

    st.caption(
        "Los gráficos 2 y 6 omiten los países sin dato de PIB. Cada punto es un país "
        "en un año determinado."
    )

# ===== PESTAÑA 3: VALIDACIÓN ESTADÍSTICA =====
with tab3:
    st.subheader("Validación estadística")
    st.write(
        "**Pregunta:** ¿la esperanza de vida es realmente distinta entre países "
        "desarrollados y en desarrollo, o la diferencia podría ser casualidad?"
    )

    # Es la misma prueba de la Tarea 3 (prueba t de Welch). Usa TODOS los datos,
    # no los filtrados, para que el resultado coincida con la Tarea 3.
    datos = df[["Status", VIDA]].dropna()
    desarrollado = datos[datos["Status"] == "Developed"][VIDA]
    en_desarrollo = datos[datos["Status"] == "Developing"][VIDA]
    t, p = stats.ttest_ind(desarrollado, en_desarrollo, equal_var=False)
    diferencia = desarrollado.mean() - en_desarrollo.mean()

    k1, k2, k3 = st.columns(3)
    k1.metric("Promedio países desarrollados", f"{desarrollado.mean():.1f} años")
    k2.metric("Promedio países en desarrollo", f"{en_desarrollo.mean():.1f} años")
    k3.metric("Diferencia", f"{diferencia:.1f} años")

    # Interpretación en lenguaje claro (sin jerga)
    if p < 0.05:
        st.success(
            f"La diferencia de unos {diferencia:.0f} años es demasiado grande para "
            "explicarse por casualidad: los países desarrollados viven más años en "
            "promedio que los países en desarrollo."
        )
    else:
        st.info("La diferencia observada podría deberse al azar.")

    st.info(
        "Un límite a tener en cuenta: cada país aparece varias veces (una por año), "
        "así que las cifras son una buena guía general, pero no una medida exacta. "
        "Además, esta prueba muestra que hay una diferencia, no explica por qué existe."
    )

    with st.expander("Ver detalle técnico (opcional)"):
        st.write(f"Prueba t de Welch: t = {t:.2f}, valor p = {p:.3g}")
        st.write("Hipótesis nula: no hay diferencia entre los dos promedios. Se rechaza.")

# ===== PESTAÑA 4: HALLAZGOS =====
with tab4:
    st.subheader("Hallazgos")

    # >>> BORRADOR: redactado a partir de TUS conclusiones de la Tarea 3.
    # >>> Antes de entregar: léelo, compruébalo contra tus gráficos, y reescríbelo
    # >>> con tus propias palabras. Declara en la Bitácora de IA que partiste de
    # >>> un borrador generado con ayuda de IA y qué cambiaste.
    st.markdown("### ¿Qué analicé?")
    st.markdown(
        "Revisé información de 193 países entre los años 2000 y 2015, reunida por la "
        "Organización Mundial de la Salud y las Naciones Unidas. Para cada país y año "
        "hay datos sobre cuántos años vive en promedio su población (la esperanza de "
        "vida) y sobre educación, economía y salud, por ejemplo los años de estudio y "
        "las muertes de adultos. Comparé sobre todo los países considerados "
        "«desarrollados» con los «en desarrollo»."
    )

    st.markdown("### ¿Qué encontré?")
    st.markdown(
        "- **Hay una brecha grande.** En promedio, las personas en países desarrollados "
        "viven unos 79 años y en países en desarrollo unos 67: unos 12 años de diferencia.\n"
        "- **Estudio y vida van de la mano.** Los países con más años de escolaridad "
        "suelen tener una esperanza de vida mayor, y los que pierden más adultos "
        "suelen tener una menor.\n"
        "- **Todos mejoraron, y la brecha se achicó un poco.** Entre 2000 y 2015 la "
        "esperanza de vida promedio subió de 66,8 a 71,6 años, y la diferencia entre "
        "los dos grupos pasó de unos 12,2 a unos 11 años."
    )

    # Dos gráficos que ilustran los hallazgos (con todos los datos, sin filtros)
    g1, g2 = st.columns(2)
    with g1:
        figa, axa = plt.subplots(figsize=(6, 4))
        sns.lineplot(data=df, x="Year", y=VIDA, hue="Estado", palette=COLORES_ES,
                     marker="o", errorbar=None, ax=axa)
        axa.set_title("Los dos grupos viven más cada año, pero la brecha sigue")
        axa.set_xlabel("Año")
        axa.set_ylabel("Años de vida promedio")
        axa.legend(title="Tipo de país")
        st.pyplot(figa)
    with g2:
        figb, axb = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=df, x=ESCOLARIDAD, y=VIDA, hue="Estado",
                        palette=COLORES_ES, alpha=0.5, ax=axb)
        axb.set_title("Más años de estudio, más años de vida")
        axb.set_xlabel("Años de escolaridad")
        axb.set_ylabel("Años de vida promedio")
        axb.legend(title="Tipo de país")
        st.pyplot(figb)

    st.markdown("### ¿Qué significa?")
    st.markdown(
        "La diferencia entre los dos grupos es real y no se debe a la casualidad. "
        "Pero ojo: que dos cosas vayan juntas no prueba que una cause la otra. "
        "Estudiar más suele ir acompañado de mejor economía, mejor alimentación y más "
        "hospitales, y es probable que todo eso influya a la vez. Además, cada país "
        "aparece varias veces en los datos y faltan cifras en algunos indicadores, "
        "por lo que los números son una guía general y no una medida exacta."
    )

    st.markdown("### ¿Qué se recomendaría?")
    st.markdown(
        "- Mirar primero a los países con menos años de estudio y más muertes de "
        "adultos: son los que más lejos están del promedio.\n"
        "- Pensar la educación y la salud como un conjunto, en vez de intervenir en "
        "una sola cosa.\n"
        "- Seguir midiendo cada año si la brecha entre grupos se achica o se amplía.\n"
        "- Completar los datos que faltan antes de tomar decisiones importantes."
    )
