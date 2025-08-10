import streamlit as st
import plotly.express as px
import seaborn as sns

# Configuração da página
st.set_page_config(page_title="Análise Penguins", layout="wide")

st.title("🐧 Análise do Dataset Pinguins")

# Carregar dataset
penguins = sns.load_dataset("penguins").dropna()  # Remove linhas com valores nulos

# 1 - Dispersão: bill_length_mm vs bill_depth_mm
figura1 = px.scatter(
    penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    color="species",
    size="body_mass_g",
    title="Comprimento x Profundidade do Bico por Espécie",
    labels={"bill_length_mm": "Comprimento do Bico (mm)", "bill_depth_mm": "Profundidade do Bico (mm)"}
)
st.plotly_chart(figura1, use_container_width=True)

# 2 - Histograma de body_mass_g
figura2 = px.histogram(
    penguins,
    x="body_mass_g",
    nbins=20,
    color="species",
    barmode="overlay",
    title="Distribuição de Massa Corporal por Espécie",
    labels={"body_mass_g": "Massa Corporal (g)"}
)
st.plotly_chart(figura2, use_container_width=True)

# 3 - Boxplot de body_mass_g por ilha
figura3 = px.box(
    penguins,
    x="island",
    y="body_mass_g",
    color="island",
    title="Distribuição de Massa Corporal por Ilha",
    labels={"body_mass_g": "Massa Corporal (g)", "island": "Ilha"}
)
st.plotly_chart(figura3, use_container_width=True)

# 4 - Barras agrupadas: média de comprimento do bico por espécie e sexo
figura4 = px.bar(
    penguins.groupby(["species", "sex"], as_index=False)["bill_length_mm"].mean(),
    x="species",
    y="bill_length_mm",
    color="sex",
    barmode="group",
    title="Comprimento Médio do Bico por Espécie e Sexo",
    labels={"bill_length_mm": "Comprimento do Bico (mm)", "species": "Espécie"}
)
st.plotly_chart(figura4, use_container_width=True)

# 5 - Dispersão com facet por ilha
figura5 = px.scatter(
    penguins,
    x="flipper_length_mm",
    y="body_mass_g",
    color="species",
    facet_col="island",
    title="Massa Corporal x Comprimento da Nadadeira por Ilha",
    labels={"flipper_length_mm": "Comprimento da Nadadeira (mm)", "body_mass_g": "Massa Corporal (g)"}
)
st.plotly_chart(figura5, use_container_width=True)
