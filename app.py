
import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# CONFIGURAÇÃO
# ==========================================

st.set_page_config(
    page_title="Agente de Afiliados - Mercado Livre",
    page_icon="🛒",
    layout="wide"
)

# ==========================================
# CABEÇALHO
# ==========================================

st.title("🛒 Agente Inteligente de Afiliados")
st.caption("Mercado Livre | Monitoramento e oportunidades de vendas")

st.divider()

# ==========================================
# MENU LATERAL
# ==========================================

st.sidebar.title("⚙️ Configurações")

pagina = st.sidebar.radio(
    "Navegação",
    [
        "Visão geral",
        "Produtos",
        "Ranking de oportunidades",
        "Campanhas",
        "Histórico"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Monitoramento")

intervalo = st.sidebar.selectbox(
    "Intervalo de consulta",
    [15, 30, 60],
    index=1,
    format_func=lambda x: f"A cada {x} minutos"
)

st.sidebar.caption(
    "O monitoramento automático será ativado "
    "após a integração com as fontes de dados."
)

st.sidebar.divider()

st.sidebar.caption("Versão 0.1 - Projeto experimental")

# ==========================================
# VISÃO GERAL
# ==========================================

if pagina == "Visão geral":

    st.subheader("Painel de controle")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Produtos monitorados", "0")
    col2.metric("Oportunidades encontradas", "0")
    col3.metric("Campanhas preparadas", "0")
    col4.metric("Comissões registradas", "R$ 0,00")

    st.info(
        "O agente está configurado para iniciar. "
        "A coleta de produtos será implementada "
        "na próxima etapa."
    )

    st.subheader("Categorias de oportunidades")

    c1, c2, c3 = st.columns(3)

    c1.markdown("### 🔁 Recorrentes")
    c1.write("Produtos com procura consistente.")

    c2.markdown("### 🚀 Virais")
    c2.write("Produtos com sinais de crescimento.")

    c3.markdown("### 📅 Sazonais")
    c3.write("Produtos associados a datas e épocas.")

    st.subheader("Últimas atividades")

    st.write(
        "Nenhuma atividade registrada. "
        "O histórico será preenchido após a ativação do agente."
    )

    st.caption(
        f"Painel iniciado em {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
    )

# ==========================================
# PRODUTOS
# ==========================================

elif pagina == "Produtos":

    st.subheader("Cadastro e monitoramento de produtos")

    st.write(
        "Aqui serão apresentados os produtos encontrados "
        "nas consultas ao Mercado Livre."
    )

    st.dataframe(
        pd.DataFrame(
            columns=[
                "Produto",
                "Categoria",
                "Preço",
                "Tendência",
                "Comissão",
                "Última atualização"
            ]
        ),
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# RANKING
# ==========================================

elif pagina == "Ranking de oportunidades":

    st.subheader("Ranking inteligente")

    categoria = st.selectbox(
        "Filtrar categoria",
        ["Todas", "Recorrentes", "Virais", "Sazonais"]
    )

    st.write(f"Categoria selecionada: {categoria}")

    st.info(
        "O ranking será calculado automaticamente "
        "com base nos dados coletados e nos indicadores "
        "de potencial de comissão."
    )

# ==========================================
# CAMPANHAS
# ==========================================

elif pagina == "Campanhas":

    st.subheader("Central de campanhas")

    st.write(
        "Nesta área serão preparados os textos, "
        "links de afiliados e materiais de divulgação."
    )

    st.warning(
        "As campanhas serão submetidas à aprovação "
        "antes de qualquer publicação."
    )

# ==========================================
# HISTÓRICO
# ==========================================

elif pagina == "Histórico":

    st.subheader("Histórico de monitoramento")

    st.write(
        "Aqui ficará o histórico de preços, tendências, "
        "produtos identificados e resultados das campanhas."
    )

    st.dataframe(
        pd.DataFrame(
            columns=[
                "Data",
                "Produto",
                "Preço observado",
                "Pontuação",
                "Categoria"
            ]
        ),
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.caption(
    "Agente de Afiliados Mercado Livre | "
    "Versão experimental 0.1 | "
    "Execução local"
)
