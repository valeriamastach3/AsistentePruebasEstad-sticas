import streamlit as st

st.title("Asistente para Seleccionar Pruebas Estadísticas")
st.write("Este dashboard te ayuda a elegir la prueba estadística adecuada según tu diseño y tipo de datos.")

# ---- Entrada 1: Tipo de variable ----
tipo_variable = st.selectbox(
    "1. ¿Qué tipo de variable es tu variable dependiente?",
    ["Numérica continua", "Ordinal", "Categórica"]
)

# ---- Entrada 2: Número de grupos ----
num_grupos = st.selectbox(
    "2. ¿Cuántos grupos o condiciones estás comparando?",
    ["1", "2", "3 o más"]
)

# ---- Entrada 3: Grupos independientes o relacionados ----
tipo_diseno = st.selectbox(
    "3. ¿Tus grupos son independientes o relacionados (pareados)?",
    ["Independientes", "Relacionados"]
)

# ---- Entrada 4: Normalidad ----
normalidad = st.selectbox(
    "4. ¿Tus datos cumplen normalidad?",
    ["Sí", "No", "No estoy seguro/a"]
)

st.markdown("---")
st.subheader("Prueba estadística recomendada")

# ---- Lógica de recomendación ----
if tipo_variable == "Categórica":
    if num_grupos in ["2", "3 o más"]:
        st.success("👉 **Chi-cuadrada** (para tablas de contingencia)")
    else:
        st.info("No aplica: una sola categoría no puede analizarse sola.")

elif tipo_variable == "Ordinal":
    if num_grupos == "2":
        if tipo_diseno == "Independientes":
            st.success("👉 **U de Mann-Whitney**")
        else:
            st.success("👉 **Prueba de Wilcoxon**")
    else:
        st.success("👉 **Kruskal–Wallis** (si son independientes) o Friedman (si son relacionados)")

elif tipo_variable == "Numérica continua":
    if num_grupos == "2":
        if tipo_diseno == "Independientes":
            if normalidad == "Sí":
                st.success("👉 **t de Student para muestras independientes**")
            else:
                st.success("👉 **U de Mann-Whitney** (si no hay normalidad)")
        else:  # relacionados
            if normalidad == "Sí":
                st.success("👉 **t de Student para muestras relacionadas**")
            else:
                st.success("👉 **Wilcoxon**")

    elif num_grupos == "3 o más":
        if tipo_diseno == "Independientes":
            if normalidad == "Sí":
                st.success("👉 **ANOVA de un factor**")
            else:
                st.success("👉 **Kruskal–Wallis**")
        else:
            if normalidad == "Sí":
                st.success("👉 **ANOVA de medidas repetidas**")
            else:
                st.success("👉 **Friedman**")

    else:
        st.info("Si solo tienes un grupo, puedes usar correlación o regresión.")

# ---- Correlación ----
st.markdown("---")
st.subheader("¿Buscas relaciones entre variables?")
tipo_corr = st.selectbox(
    "Selecciona si deseas obtener recomendación de correlación:",
    ["No", "Sí"]
)

if tipo_corr == "Sí":
    tipo_datos_corr = st.selectbox(
        "¿Tus datos son normales?",
        ["Sí", "No"]
    )
    if tipo_datos_corr == "Sí":
        st.success("👉 **Correlación de Pearson**")
    else:
        st.success("👉 **Correlación de Spearman**")

# ---- Regresión ----
st.markdown("---")
st.subheader("¿Quieres hacer predicciones?")
regresion = st.selectbox(
    "Selecciona si deseas recomendación sobre regresión:",
    ["No", "Sí"]
)

if regresion == "Sí":
    st.success("👉 **Regresión lineal simple** (si solo hay un predictor)")
