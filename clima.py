import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# ---------------------------------------------------------
# Configuração da página
# ---------------------------------------------------------
st.set_page_config(
    page_title="Relatório Meteorológico - Florianópolis",
    page_icon="🌤️",
    layout="wide"
)

# Coordenadas de Florianópolis - SC
LATITUDE = -27.5954
LONGITUDE = -48.5480

# ---------------------------------------------------------
# Estilo visual
# ---------------------------------------------------------
st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }
        .subtitle {
            color: #777;
            margin-bottom: 1.5rem;
        }
        div[data-testid="stMetric"] {
            background-color: #f3f6fa;
            border: 1px solid #e3e8ef;
            padding: 16px;
            border-radius: 12px;
        }
        .source-note {
            color: #777;
            font-size: 0.85rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Consulta à API Open-Meteo
# ---------------------------------------------------------
@st.cache_data(ttl=1800)
def consultar_clima():
    url = "https://api.open-meteo.com/v1/forecast"

    parametros = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": "temperature_2m_max,temperature_2m_min",
        "past_days": 6,
        "forecast_days": 1,
        "timezone": "America/Sao_Paulo"
    }

    resposta = requests.get(url, params=parametros, timeout=20)
    resposta.raise_for_status()
    dados = resposta.json()

    datas = dados["daily"]["time"]
    maximas = dados["daily"]["temperature_2m_max"]
    minimas = dados["daily"]["temperature_2m_min"]

    tabela = pd.DataFrame({
        "Data": pd.to_datetime(datas).strftime("%d/%m/%Y"),
        "Temperatura máxima (°C)": maximas,
        "Temperatura mínima (°C)": minimas
    })

    return tabela


# ---------------------------------------------------------
# Cabeçalho
# ---------------------------------------------------------
st.markdown(
    '<div class="main-title">🌤️ Relatório Meteorológico</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Florianópolis – Santa Catarina, Brasil</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Coordenadas: {LATITUDE}, {LONGITUDE}  |  "
    "Dados meteorológicos fornecidos pela Open-Meteo"
)

# ---------------------------------------------------------
# Botão para atualizar os dados
# ---------------------------------------------------------
col_botao, col_espaco = st.columns([1, 5])

with col_botao:
    if st.button("🔄 Atualizar informações", use_container_width=True):
        consultar_clima.clear()

# ---------------------------------------------------------
# Exibição dos dados
# ---------------------------------------------------------
try:
    with st.spinner("Consultando dados meteorológicos..."):
        df = consultar_clima()

    if df.empty:
        st.warning("A API não retornou dados meteorológicos.")
    else:
        maior_temperatura = df["Temperatura máxima (°C)"].max()
        menor_temperatura = df["Temperatura mínima (°C)"].min()
        media_maximas = df["Temperatura máxima (°C)"].mean()
        media_minimas = df["Temperatura mínima (°C)"].mean()

        st.subheader("Resumo do período")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Maior temperatura", f"{maior_temperatura:.1f} °C")
        c2.metric("Menor temperatura", f"{menor_temperatura:.1f} °C")
        c3.metric("Média das máximas", f"{media_maximas:.1f} °C")
        c4.metric("Média das mínimas", f"{media_minimas:.1f} °C")

        st.divider()
        st.subheader("Temperaturas por dia")

        tabela_formatada = (
            df.style
            .format({
                "Temperatura máxima (°C)": "{:.1f} °C",
                "Temperatura mínima (°C)": "{:.1f} °C"
            })
            .background_gradient(
                subset=["Temperatura máxima (°C)"],
                cmap="YlOrRd"
            )
            .background_gradient(
                subset=["Temperatura mínima (°C)"],
                cmap="Blues"
            )
        )

        st.dataframe(
            tabela_formatada,
            use_container_width=True,
            hide_index=True
        )

        st.markdown(
            '<p class="source-note">Período: sete datas, incluindo hoje. '
            'Os valores do dia atual podem estar incompletos. '
            'A consulta é armazenada em cache por 30 minutos.</p>',
            unsafe_allow_html=True
        )

        st.caption(
            "Última consulta nesta sessão: "
            + datetime.now().strftime("%d/%m/%Y às %H:%M:%S")
        )

except requests.RequestException as erro:
    st.error(
        "Não foi possível consultar a API meteorológica. "
        "Verifique sua conexão com a internet e tente novamente."
    )
    st.caption(f"Detalhes técnicos: {erro}")

except (KeyError, ValueError, TypeError) as erro:
    st.error("Os dados recebidos da API estão em um formato inesperado.")
    st.caption(f"Detalhes técnicos: {erro}")
