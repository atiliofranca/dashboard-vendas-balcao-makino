import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date
import os
import io
import json
import warnings
import logging

# Suprimir warnings desnecessários
warnings.filterwarnings('ignore')
logging.getLogger('streamlit').setLevel(logging.ERROR)
logging.getLogger('plotly').setLevel(logging.ERROR)

# Configuração específica para Plotly
import plotly.io as pio
pio.templates.default = "plotly_white"

# Suprimir warnings específicos do Plotly
import plotly.graph_objects as go
go.Figure().update_layout = lambda **kwargs: None

# Configurar ambiente para suprimir warnings
import os
os.environ['PLOTLY_SILENCE_DEPRECATION_WARNINGS'] = '1'

# Configuração da página
st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Configuração de tema
def apply_theme():
    """Aplica o tema selecionado com layout idêntico"""
    theme = st.session_state.get('theme', 'light')
    
    if theme == 'dark':
        st.markdown("""
        <style>
        /* Garantir layout idêntico em ambos os modos */
        .stApp {
            background-color: #0e1117 !important;
            color: #fafafa !important;
        }
        .main .block-container {
            background-color: #0e1117 !important;
            padding-top: 1rem !important;
            padding-bottom: 1rem !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        .stSidebar {
            background-color: #262730 !important;
        }
        .stSidebar .sidebar-content {
            background-color: #262730 !important;
        }
        /* Forçar mesmo espaçamento para todos os elementos */
        .stMetric {
            background-color: transparent !important;
            border: none !important;
            padding: 0.5rem !important;
            margin: 0 !important;
        }
        .stDataFrame {
            background-color: transparent !important;
        }
        /* Garantir que gráficos tenham mesmo tamanho */
        .js-plotly-plot {
            width: 100% !important;
            height: auto !important;
        }
        /* Forçar mesmo espaçamento para headers */
        .stHeader {
            margin-bottom: 1rem !important;
        }
        /* Garantir mesmo espaçamento para colunas */
        .stColumns {
            gap: 1rem !important;
        }
        </style>
        """, unsafe_allow_html=True)
    else:
        # Modo claro - aplicar CSS para garantir mesmo layout e texto escuro
        st.markdown("""
        <style>
        /* Garantir layout idêntico em ambos os modos */
        .stApp {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .main .block-container {
            background-color: #ffffff !important;
            color: #262730 !important;
            padding-top: 1rem !important;
            padding-bottom: 1rem !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        .stSidebar {
            background-color: #f0f2f6 !important;
            color: #262730 !important;
        }
        .stSidebar .sidebar-content {
            background-color: #f0f2f6 !important;
            color: #262730 !important;
        }
        /* Forçar texto escuro em todos os elementos */
        .stMarkdown, .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4, .stMarkdown h5, .stMarkdown h6 {
            color: #262730 !important;
        }
        /* Selectbox - texto branco dentro da caixa, label preto */
        .stSelectbox label {
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] {
            color: #ffffff !important;
        }
        .stSelectbox div[data-baseweb="select"] input {
            color: #ffffff !important;
        }
        .stSelectbox div[data-baseweb="select"] div {
            color: #ffffff !important;
        }
        .stDateInput, .stDateInput label, .stDateInput div {
            color: #262730 !important;
        }
        .stButton, .stButton button {
            color: #262730 !important;
        }
        .stTabs, .stTabs button {
            color: #262730 !important;
        }
        .stTextInput, .stTextInput label, .stTextInput input {
            color: #262730 !important;
        }
        /* Forçar mesmo espaçamento para todos os elementos */
        .stMetric {
            background-color: transparent !important;
            border: none !important;
            padding: 0.5rem !important;
            margin: 0 !important;
            color: #262730 !important;
        }
        .stMetric label {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] div {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] span {
            color: #262730 !important;
        }
        .stDataFrame {
            background-color: transparent !important;
            color: #262730 !important;
        }
        /* Garantir que gráficos tenham mesmo tamanho */
        .js-plotly-plot {
            width: 100% !important;
            height: auto !important;
        }
        /* Forçar mesmo espaçamento para headers */
        .stHeader {
            margin-bottom: 1rem !important;
            color: #262730 !important;
        }
        /* Garantir mesmo espaçamento para colunas */
        .stColumns {
            gap: 1rem !important;
        }
        /* Forçar texto escuro em elementos específicos */
        .stAlert, .stAlert p {
            color: #262730 !important;
        }
        .stSuccess, .stSuccess p {
            color: #262730 !important;
        }
        .stWarning, .stWarning p {
            color: #262730 !important;
        }
        .stError, .stError p {
            color: #262730 !important;
        }
        .stInfo, .stInfo p {
            color: #262730 !important;
        }
        /* Forçar texto preto em elementos de texto básicos */
        .stMarkdown, .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4, .stMarkdown h5, .stMarkdown h6 {
            color: #262730 !important;
        }
        /* Métricas - valores em preto para contraste */
        .stMetric label {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] div {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] span {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] p {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] h1, 
        .stMetric div[data-testid="metric-container"] h2, 
        .stMetric div[data-testid="metric-container"] h3, 
        .stMetric div[data-testid="metric-container"] h4, 
        .stMetric div[data-testid="metric-container"] h5, 
        .stMetric div[data-testid="metric-container"] h6 {
            color: #262730 !important;
        }
        /* Menus e botões - texto branco */
        .stButton button {
            color: #ffffff !important;
        }
        .stSelectbox label {
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] * {
            color: #ffffff !important;
        }
        .stSelectbox div[data-baseweb="select"] input {
            color: #ffffff !important;
        }
        .stSelectbox div[data-baseweb="select"] div {
            color: #ffffff !important;
        }
        .stDateInput label {
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] {
            color: #ffffff !important;
        }
        .stDateInput div[data-baseweb="input"] input {
            color: #ffffff !important;
        }
        .stTabs button {
            color: #262730 !important;
        }
        .stTextInput label {
            color: #262730 !important;
        }
        .stTextInput input {
            color: #ffffff !important;
        }
        /* CSS específico para elementos com baixo contraste */
        .stCheckbox label {
            color: #262730 !important;
        }
        .stRadio label {
            color: #262730 !important;
        }
        .stSlider label {
            color: #262730 !important;
        }
        /* Forçar texto preto em todos os elementos de texto que não são inputs */
        .stSidebar .stMarkdown {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown p {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown h1, 
        .stSidebar .stMarkdown h2, 
        .stSidebar .stMarkdown h3, 
        .stSidebar .stMarkdown h4, 
        .stSidebar .stMarkdown h5, 
        .stSidebar .stMarkdown h6 {
            color: #262730 !important;
        }
        /* CSS específico para texto preto em elementos de texto */
        .stMarkdown, .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
        .stSelectbox label, .stDateInput label, .stTextInput label, .stRadio label, .stSlider label,
        .stMetric label {
            color: #262730 !important;
        }
        /* CSS específico para as abas do gerenciar vendedores */
        .stTabs button {
            color: #262730 !important;
        }
        .stTabs button[aria-selected="true"] {
            color: #262730 !important;
        }
        .stTabs button[aria-selected="false"] {
            color: #262730 !important;
        }
        .stTabs button span {
            color: #262730 !important;
        }
        .stTabs button div {
            color: #262730 !important;
        }
        .stTabs button * {
            color: #262730 !important;
        }
        /* CSS específico APENAS para valores das métricas do resumo de vendas */
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] * {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] span {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] p {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] h1, 
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] h2, 
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] h3, 
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] h4, 
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] h5, 
        .stMetric div[data-testid="metric-container"] div[data-testid="metric-value"] h6 {
            color: #262730 !important;
        }
        /* CSS adicional para garantir que os valores sejam pretos */
        .stMetric div[data-testid="metric-container"] > div:last-child {
            color: #262730 !important;
        }
        .stMetric div[data-testid="metric-container"] > div:last-child * {
            color: #262730 !important;
        }
        /* CSS específico para o texto "Modo Escuro" */
        .stCheckbox label {
            color: #262730 !important;
        }
        .stCheckbox label p {
            color: #262730 !important;
        }
        .stCheckbox label span {
            color: #262730 !important;
        }
        /* Exceções para inputs e elementos interativos */
        .stButton button,
        .stSelectbox div[data-baseweb="select"] *,
        .stDateInput div[data-baseweb="input"] *,
        .stTextInput input {
            color: #ffffff !important;
        }
        /* Interruptor com bordas pretas e fundo mais visível */
        .stCheckbox input[type="checkbox"] {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        .stCheckbox .stCheckbox > div {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        .stCheckbox div[data-testid="stCheckbox"] {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        .stCheckbox div[data-testid="stCheckbox"] > div {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        /* CSS para toggle switch específico */
        .stToggle {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        .stToggle > div {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        /* CSS para elementos de toggle */
        [data-testid="stToggle"] {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        [data-testid="stToggle"] > div {
            border: 3px solid #262730 !important;
            background-color: #f0f2f6 !important;
        }
        /* Garantir texto branco em TODOS os botões */
        .stButton button {
            color: #ffffff !important;
        }
        .stButton button * {
            color: #ffffff !important;
        }
        .stButton button span {
            color: #ffffff !important;
        }
        .stButton button div {
            color: #ffffff !important;
        }
        /* CSS específico para botões da sidebar */
        .stSidebar .stButton button {
            color: #ffffff !important;
        }
        .stSidebar .stButton button * {
            color: #ffffff !important;
        }
        .stSidebar .stButton button span {
            color: #ffffff !important;
        }
        /* CSS específico para botões de upload */
        .stFileUploader button {
            color: #ffffff !important;
        }
        .stFileUploader button * {
            color: #ffffff !important;
        }
        .stFileUploader button span {
            color: #ffffff !important;
        }
        .stFileUploader div[data-testid="stFileUploader"] button {
            color: #ffffff !important;
        }
        .stFileUploader div[data-testid="stFileUploader"] button * {
            color: #ffffff !important;
        }
        /* CSS específico para botões de interface (não métricas) */
        .stButton button,
        .stSidebar .stButton button,
        .stFileUploader button,
        .stFileUploader div[data-testid="stFileUploader"] button {
            color: #ffffff !important;
        }
        .stButton button *,
        .stSidebar .stButton button *,
        .stFileUploader button *,
        .stFileUploader div[data-testid="stFileUploader"] button * {
            color: #ffffff !important;
        }
        </style>
        """, unsafe_allow_html=True)

# Função para gerenciar vendedores
def load_vendedores():
    """Carrega vendedores do session state"""
    if 'vendedores' not in st.session_state:
        # Vendedores iniciais
        vendedores_iniciais = {
            '107': 'MANUELE',
            '114': 'NATALIA LUSTOS', 
            '123': 'LUCA BERTOLI',
            '118': 'YURI JESUS',
            '67': 'FREDSON JUNIOR',
            '34': 'DENILSON ARANTES'
        }
        st.session_state.vendedores = vendedores_iniciais
    return st.session_state.vendedores

def save_vendedor(codigo, nome):
    """Salva um novo vendedor"""
    st.session_state.vendedores[codigo] = nome

def delete_vendedor(codigo):
    """Remove um vendedor"""
    if codigo in st.session_state.vendedores:
        del st.session_state.vendedores[codigo]

def update_vendedor(codigo_antigo, codigo_novo, nome):
    """Atualiza um vendedor"""
    if codigo_antigo in st.session_state.vendedores:
        del st.session_state.vendedores[codigo_antigo]
    st.session_state.vendedores[codigo_novo] = nome

# Função para carregar dados de vendas
@st.cache_data
def load_vendas():
    """Carrega e processa dados de vendas"""
    try:
        # Ler o arquivo vendas.csv
        df = pd.read_csv('vendas.csv', sep=';', encoding='latin-1', skiprows=24)
        
        # Limpar dados
        df = df.dropna(subset=['DATA'])
        
        # Converter colunas
        df['DATA'] = pd.to_datetime(df['DATA'], format='%d/%m/%Y', errors='coerce')
        df['VEND.'] = df['VEND.'].astype(str).str.strip().str.replace('"', '')
        df['VR. BRUTO'] = pd.to_numeric(df['VR. BRUTO'].str.replace(',', '.'), errors='coerce')
        df['VR. LIQ.'] = pd.to_numeric(df['VR. LIQ.'].str.replace(',', '.'), errors='coerce')
        
        return df
    except Exception as e:
        st.error(f"Erro ao carregar vendas: {e}")
        return pd.DataFrame()

def filter_vendas_by_vendedores(df, vendedores_cadastrados):
    """Filtra vendas apenas para vendedores cadastrados"""
    if df.empty:
        return df
    return df[df['VEND.'].isin(vendedores_cadastrados.keys())]

# Função para atualizar arquivo
def update_file(file_type, uploaded_file):
    """Atualiza arquivo CSV"""
    try:
        filename = "vendas.csv"
        
        # Salvar arquivo
        with open(filename, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Limpar cache
        st.cache_data.clear()
        
        st.success(f"Arquivo {filename} atualizado com sucesso!")
        st.rerun()
        
    except Exception as e:
        st.error(f"Erro ao atualizar arquivo: {e}")

# Interface principal
def main():
    # Aplicar tema
    apply_theme()
    
    st.title("📊 Dashboard de Vendas")
    st.markdown("---")
    
    # Carregar dados
    vendedores_cadastrados = load_vendedores()
    vendas_df = load_vendas()
    
    # Filtrar vendas apenas para vendedores cadastrados
    vendas_df = filter_vendas_by_vendedores(vendas_df, vendedores_cadastrados)
    
    if vendas_df.empty:
        st.error("Nenhuma venda encontrada para os vendedores cadastrados.")
        return
    
    # Sidebar - Seletor de tema no topo
    st.sidebar.header("🌙 Tema")
    theme = st.sidebar.toggle(
        "Modo Escuro",
        value=st.session_state.get('theme', 'light') == 'dark',
        key="theme_toggle"
    )
    
    if theme:
        st.session_state.theme = 'dark'
    else:
        st.session_state.theme = 'light'
    
    # Aplicar tema após mudança
    if theme != (st.session_state.get('theme_previous', 'light') == 'dark'):
        st.session_state.theme_previous = st.session_state.theme
        st.rerun()
    
    # Sidebar para filtros
    st.sidebar.header("🔍 Filtros")
    
    # Inicializar filtros no session state
    if 'filtro_data_inicio' not in st.session_state:
        st.session_state.filtro_data_inicio = None
    if 'filtro_data_fim' not in st.session_state:
        st.session_state.filtro_data_fim = None
    if 'filtro_vendedor' not in st.session_state:
        st.session_state.filtro_vendedor = "Todos"
    if 'ordenacao_detalhamento' not in st.session_state:
        st.session_state.ordenacao_detalhamento = False  # False = decrescente (padrão)
    
    # Filtro de data
    if not vendas_df.empty:
        min_date = vendas_df['DATA'].min().date()
        max_date = vendas_df['DATA'].max().date()
        
        # Calcular últimos 7 dias como padrão
        from datetime import timedelta
        data_fim_padrao = max_date
        data_inicio_padrao = max_date - timedelta(days=6)
        
        # Usar valores do session state se disponíveis, senão usar padrão
        data_inicio = st.session_state.filtro_data_inicio if st.session_state.filtro_data_inicio else data_inicio_padrao
        data_fim = st.session_state.filtro_data_fim if st.session_state.filtro_data_fim else data_fim_padrao
        
        date_range = st.sidebar.date_input(
            "Selecione o período:",
            value=(data_inicio, data_fim),
            min_value=min_date,
            max_value=max_date,
            key=f"date_filter_{st.session_state.get('reset_counter', 0)}"
        )
        
        # Atualizar session state
        if len(date_range) == 2:
            st.session_state.filtro_data_inicio = date_range[0]
            st.session_state.filtro_data_fim = date_range[1]
            vendas_filtradas = vendas_df[
                (vendas_df['DATA'].dt.date >= date_range[0]) & 
                (vendas_df['DATA'].dt.date <= date_range[1])
            ]
        else:
            vendas_filtradas = vendas_df
    else:
        vendas_filtradas = vendas_df
    
    # Filtro de vendedor
    if not vendas_filtradas.empty:
        # Obter vendedores únicos que têm vendas no período filtrado
        vendedores_com_vendas = vendas_filtradas['VEND.'].unique()
        
        # Criar lista de vendedores com nome e código
        vendedores_options = []
        for codigo in vendedores_com_vendas:
            nome = vendedores_cadastrados.get(codigo, f"Vendedor {codigo}")
            vendedores_options.append(f"{codigo} - {nome}")
        
        vendedores_options.sort()
        
        # Adicionar opção "Todos"
        vendedores_options = ["Todos"] + vendedores_options
        
        # Usar valor do session state
        vendedor_atual = st.session_state.filtro_vendedor
        if vendedor_atual not in vendedores_options:
            vendedor_atual = "Todos"
        
        vendedor_selecionado = st.sidebar.selectbox(
            "Selecione o vendedor:",
            vendedores_options,
            index=vendedores_options.index(vendedor_atual),
            key=f"vendedor_filter_{st.session_state.get('reset_counter', 0)}"
        )
        
        # Atualizar session state
        st.session_state.filtro_vendedor = vendedor_selecionado
        
        # Aplicar filtro de vendedor
        if vendedor_selecionado != "Todos":
            codigo_vendedor = vendedor_selecionado.split(" - ")[0]
            vendas_filtradas = vendas_filtradas[vendas_filtradas['VEND.'] == codigo_vendedor]
    
    # Botão de reset (sem linha separadora)
    if st.sidebar.button("🔄 Reset Filtros"):
        if not vendas_df.empty:
            # Calcular última semana baseada na data atual, mas respeitando o range dos dados
            from datetime import datetime, timedelta
            hoje = datetime.now().date()
            
            # Usar a data máxima dos dados como referência se hoje estiver fora do range
            if hoje > max_date:
                data_fim_reset = max_date
                data_inicio_reset = max_date - timedelta(days=6)
            elif hoje < min_date:
                data_fim_reset = min_date + timedelta(days=6)
                data_inicio_reset = min_date
            else:
                # Hoje está dentro do range, usar última semana baseada em hoje
                data_fim_reset = hoje
                data_inicio_reset = hoje - timedelta(days=6)
            
            # Garantir que as datas estejam dentro do range válido
            data_inicio_reset = max(data_inicio_reset, min_date)
            data_fim_reset = min(data_fim_reset, max_date)
            
            # Definir filtros para última semana e todos os vendedores
            st.session_state.filtro_data_inicio = data_inicio_reset
            st.session_state.filtro_data_fim = data_fim_reset
            st.session_state.filtro_vendedor = "Todos"
            
            # Resetar ordenação do detalhamento para decrescente (padrão)
            st.session_state.ordenacao_detalhamento = False
            
            # Forçar reset dos widgets usando chave dinâmica
            st.session_state.reset_counter = st.session_state.get('reset_counter', 0) + 1
            
            st.rerun()
        else:
            # Se não há dados, apenas resetar vendedor
            st.session_state.filtro_vendedor = "Todos"
            st.session_state.reset_counter = st.session_state.get('reset_counter', 0) + 1
            st.rerun()
    
    # Botão de atualização na sidebar
    st.sidebar.header("🔄 Atualizar Dados")
    
    if st.sidebar.button("📈 Atualizar Vendas"):
        st.session_state.show_vendas_upload = True
    
    # Seção de gerenciamento de vendedores
    st.sidebar.header("👥 Gerenciar Vendedores")
    
    # Aba para gerenciar vendedores
    tab1, tab2, tab3, tab4 = st.sidebar.tabs(["📋 Listar", "➕ Adicionar", "✏️ Editar", "🗑️ Excluir"])
    
    with tab1:
        st.markdown("**Vendedores Cadastrados:**")
        # Ordenar vendedores por ID crescente
        vendedores_ordenados = sorted(vendedores_cadastrados.items(), key=lambda x: int(x[0]))
        for codigo, nome in vendedores_ordenados:
            st.write(f"**{codigo}** - {nome}")
    
    with tab2:
        st.markdown("**Adicionar Vendedor:**")
        novo_codigo = st.text_input("Código:", key="novo_codigo")
        novo_nome = st.text_input("Nome:", key="novo_nome")
        if st.button("✅ Adicionar", key="add_vendedor"):
            if novo_codigo and novo_nome:
                save_vendedor(novo_codigo, novo_nome)
                st.success(f"Vendedor {novo_codigo} - {novo_nome} adicionado!")
                # Limpar campos após sucesso
                if 'novo_codigo' in st.session_state:
                    del st.session_state.novo_codigo
                if 'novo_nome' in st.session_state:
                    del st.session_state.novo_nome
                st.rerun()
            else:
                st.warning("Preencha código e nome!")
    
    with tab3:
        st.markdown("**Editar Vendedor:**")
        vendedores_lista = [f"{codigo} - {nome}" for codigo, nome in vendedores_cadastrados.items()]
        if vendedores_lista:
            # Ordenar lista por ID crescente
            vendedores_ordenados = sorted(vendedores_cadastrados.items(), key=lambda x: int(x[0]))
            vendedores_lista_ordenada = [f"{codigo} - {nome}" for codigo, nome in vendedores_ordenados]
            
            vendedor_edit = st.selectbox(
                "Selecione:", 
                ["Selecione o vendedor"] + vendedores_lista_ordenada, 
                key="edit_select"
            )
            
            if vendedor_edit and vendedor_edit != "Selecione o vendedor":
                codigo_atual = vendedor_edit.split(" - ")[0]
                nome_atual = vendedor_edit.split(" - ")[1]
                
                novo_nome_edit = st.text_input("Novo Nome:", value="", key="edit_nome", placeholder="Digite o novo nome")
                
                if st.button("✅ Salvar", key="save_edit"):
                    if novo_nome_edit:
                        update_vendedor(codigo_atual, codigo_atual, novo_nome_edit)
                        st.success("Vendedor atualizado!")
                        # Limpar campos após sucesso
                        if 'edit_select' in st.session_state:
                            del st.session_state.edit_select
                        if 'edit_nome' in st.session_state:
                            del st.session_state.edit_nome
                        st.rerun()
                    else:
                        st.warning("Digite o novo nome!")
    
    with tab4:
        st.markdown("**Excluir Vendedor:**")
        vendedores_lista = [f"{codigo} - {nome}" for codigo, nome in vendedores_cadastrados.items()]
        if vendedores_lista:
            # Ordenar lista por ID crescente
            vendedores_ordenados = sorted(vendedores_cadastrados.items(), key=lambda x: int(x[0]))
            vendedores_lista_ordenada = [f"{codigo} - {nome}" for codigo, nome in vendedores_ordenados]
            
            vendedor_excluir = st.selectbox(
                "Selecione o vendedor para excluir:", 
                ["Selecione o vendedor"] + vendedores_lista_ordenada, 
                key="excluir_select"
            )
            
            if vendedor_excluir and vendedor_excluir != "Selecione o vendedor":
                codigo_excluir = vendedor_excluir.split(" - ")[0]
                nome_excluir = vendedor_excluir.split(" - ")[1]
                
                st.warning(f"⚠️ Você está prestes a excluir o vendedor: **{codigo_excluir} - {nome_excluir}**")
                
                if st.button("✅ Confirmar Exclusão", key="confirm_excluir", type="primary"):
                    delete_vendedor(codigo_excluir)
                    st.success(f"Vendedor {codigo_excluir} - {nome_excluir} excluído com sucesso!")
                    # Limpar campo após sucesso
                    if 'excluir_select' in st.session_state:
                        del st.session_state.excluir_select
                    st.rerun()
        else:
            st.info("Nenhum vendedor cadastrado para excluir.")
    
    # Modais de upload
    if st.session_state.get('show_vendas_upload', False):
        with st.container():
            st.markdown("### 📈 Atualizar Arquivo de Vendas")
            uploaded_file = st.file_uploader(
                "Selecione o novo arquivo de vendas (CSV):",
                type=['csv'],
                key="vendas_upload"
            )
            
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("✅ Confirmar", key="confirm_vendas"):
                    if uploaded_file is not None:
                        update_file("vendas", uploaded_file)
                    else:
                        st.warning("Por favor, selecione um arquivo.")
            
            with col2:
                if st.button("❌ Cancelar", key="cancel_vendas"):
                    st.session_state.show_vendas_upload = False
                    st.rerun()
    
    # Conteúdo principal
    if not vendas_filtradas.empty:
        # Criar título dinâmico com informações de filtros
        def criar_titulo_resumo():
            # Informação do período
            if st.session_state.filtro_data_inicio and st.session_state.filtro_data_fim:
                data_inicio = st.session_state.filtro_data_inicio.strftime('%d/%m/%Y')
                data_fim = st.session_state.filtro_data_fim.strftime('%d/%m/%Y')
                
                # Verificar se é período padrão (última semana)
                from datetime import datetime, timedelta
                hoje = datetime.now().date()
                data_fim_padrao = hoje
                data_inicio_padrao = hoje - timedelta(days=6)
                
                if (st.session_state.filtro_data_inicio == data_inicio_padrao and 
                    st.session_state.filtro_data_fim == data_fim_padrao):
                    periodo_texto = "Essa semana"
                else:
                    periodo_texto = f"{data_inicio} - {data_fim}"
            else:
                periodo_texto = "Período não definido"
            
            # Informação dos vendedores
            vendedor_selecionado = st.session_state.filtro_vendedor
            if vendedor_selecionado == "Todos":
                vendedores_texto = "Todos os Vendedores"
            else:
                # Obter lista de vendedores únicos nas vendas filtradas
                vendedores_unicos = vendas_filtradas['VEND.'].unique()
                vendedores_nomes = []
                for codigo in vendedores_unicos:
                    nome = vendedores_cadastrados.get(codigo, f"Vendedor {codigo}")
                    vendedores_nomes.append(nome)
                
                if len(vendedores_nomes) == 1:
                    vendedores_texto = vendedores_nomes[0]
                elif len(vendedores_nomes) == 2:
                    vendedores_texto = f"{vendedores_nomes[0]}, {vendedores_nomes[1]}"
                else:
                    vendedores_texto = f"{vendedores_nomes[0]}, {vendedores_nomes[1]} + {len(vendedores_nomes) - 2}"
            
            return f"📈 Resumo de Vendas - {periodo_texto} - {vendedores_texto}"
        
        # Exibir título dinâmico
        st.header(criar_titulo_resumo())
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            total_vendas = vendas_filtradas['VR. LIQ.'].sum()
            st.metric("💰 Total de Vendas", f"R$ {total_vendas:,.2f}")
        
        with col2:
            num_vendas = len(vendas_filtradas)
            st.metric("📊 Número de Vendas", f"{num_vendas:,}")
        
        with col3:
            ticket_medio = total_vendas / num_vendas if num_vendas > 0 else 0
            st.metric("🎯 Ticket Médio", f"R$ {ticket_medio:,.2f}")
        
        with col4:
            vendedores_unicos = vendas_filtradas['VEND.'].nunique()
            st.metric("👥 Vendedores Ativos", f"{vendedores_unicos}")
        
        with col5:
            total_desconto = (vendas_filtradas['VR. BRUTO'] - vendas_filtradas['VR. LIQ.']).sum()
            st.metric("💸 Total de Descontos", f"R$ {total_desconto:,.2f}")
        
        st.markdown("---")
        
        # Gráficos
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Vendas por Vendedor")
            
            # Container com chave dinâmica para reset visual
            with st.container(key=f"container_vendedor_{st.session_state.get('reset_counter', 0)}"):
                # Agrupar vendas por vendedor
                vendas_por_vendedor = vendas_filtradas.groupby('VEND.')['VR. LIQ.'].sum().reset_index()
                vendas_por_vendedor['Nome'] = vendas_por_vendedor['VEND.'].map(vendedores_cadastrados)
                vendas_por_vendedor['Nome'] = vendas_por_vendedor['Nome'].fillna(vendas_por_vendedor['VEND.'])
                
                # Criar gráfico de barras
                fig_vendedor = px.bar(
                    vendas_por_vendedor,
                    x='Nome',
                    y='VR. LIQ.',
                    title="Vendas por Vendedor",
                    labels={'VR. LIQ.': 'Valor (R$)', 'Nome': 'Vendedor'}
                )
                fig_vendedor.update_layout(xaxis_tickangle=-45)
                st.plotly_chart(fig_vendedor, width='stretch', config={'displayModeBar': False})
        
        with col2:
            st.subheader("📈 Vendas por Data")
            
            # Container com chave dinâmica para reset visual
            with st.container(key=f"container_data_{st.session_state.get('reset_counter', 0)}"):
                # Agrupar vendas por data
                vendas_por_data = vendas_filtradas.groupby('DATA')['VR. LIQ.'].sum().reset_index()
                
                # Criar gráfico de linha
                fig_data = px.line(
                    vendas_por_data,
                    x='DATA',
                    y='VR. LIQ.',
                    title="Evolução das Vendas",
                    labels={'VR. LIQ.': 'Valor (R$)', 'DATA': 'Data'}
                )
                st.plotly_chart(fig_data, width='stretch', config={'displayModeBar': False})
        
        # Tabela detalhada
        st.subheader("📋 Detalhamento das Vendas")
        
        # Preparar dados para exibição
        vendas_display = vendas_filtradas.copy()
        vendas_display['Nome Vendedor'] = vendas_display['VEND.'].map(vendedores_cadastrados)
        vendas_display['Nome Vendedor'] = vendas_display['Nome Vendedor'].fillna(vendas_display['VEND.'])
        
        # Calcular Valor Desconto (VR. BRUTO - VR. LIQ.)
        vendas_display['VR. DESCONTO'] = vendas_display['VR. BRUTO'] - vendas_display['VR. LIQ.']
        
        # Selecionar colunas para exibição
        colunas_exibir = ['DATA', 'DOCUMENTO', 'CLIENTE', 'Nome Vendedor', 'FORM. PAGTO.', 'VR. BRUTO', 'VR. DESCONTO', 'VR. LIQ.']
        vendas_display = vendas_display[colunas_exibir]
        
        # Renomear colunas
        vendas_display.columns = ['Data', 'Documento', 'Cliente', 'Vendedor', 'Forma Pagamento', 'Valor Bruto', 'Valor Desconto', 'Valor Líquido']
        
        # Formatar valores monetários
        vendas_display['Valor Bruto'] = vendas_display['Valor Bruto'].apply(lambda x: f"R$ {x:,.2f}")
        vendas_display['Valor Desconto'] = vendas_display['Valor Desconto'].apply(lambda x: f"R$ {x:,.2f}")
        vendas_display['Valor Líquido'] = vendas_display['Valor Líquido'].apply(lambda x: f"R$ {x:,.2f}")
        
        # Ordenar por data decrescente (mais recente primeiro) - padrão do reset
        vendas_display = vendas_display.sort_values('Data', ascending=st.session_state.ordenacao_detalhamento)
        
        # Formatar data para exibir apenas a data (sem hora)
        vendas_display['Data'] = vendas_display['Data'].dt.strftime('%d/%m/%Y')
        
        st.dataframe(vendas_display, width='stretch', key=f"tabela_detalhamento_{st.session_state.get('reset_counter', 0)}")
        
    else:
        st.warning("Nenhuma venda encontrada para os filtros selecionados.")
    
    # Rodapé
    st.markdown("---")
    st.markdown("Dashboard de Vendas - Desenvolvido com Streamlit")

if __name__ == "__main__":
    main()
