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

# Desabilitar menu nativo do Streamlit (canto superior direito)
st.markdown("""
<style>
/* Esconder menu nativo do Streamlit */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stDeployButton {display:none;}
div[data-testid="stToolbar"] {display:none;}
.stApp > header {display:none;}
.stApp > div[data-testid="stHeader"] {display:none;}
.stApp > div[data-testid="stToolbar"] {display:none;}
.stApp > div[data-testid="stDecoration"] {display:none;}
</style>
""", unsafe_allow_html=True)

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
        /* CSS para calendário (date picker) no tema escuro */
        div[data-baseweb="popover"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        div[data-baseweb="calendar"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        div[data-baseweb="calendar"] * {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        div[data-baseweb="calendar"] button {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        div[data-baseweb="calendar"] button:hover {
            background-color: #404040 !important;
            color: #fafafa !important;
        }
        div[data-baseweb="calendar"] div[role="gridcell"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        div[data-baseweb="calendar"] div[role="gridcell"]:hover {
            background-color: #404040 !important;
            color: #fafafa !important;
        }
        /* CSS para dropdown do selectbox no tema escuro */
        ul[data-testid="stSelectboxVirtualDropdown"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li:hover {
            background-color: #404040 !important;
            color: #fafafa !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li[aria-selected="true"] {
            background-color: #404040 !important;
            color: #fafafa !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] * {
            background-color: transparent !important;
            color: #fafafa !important;
        }
        /* CSS para checkbox/toggle no tema escuro */
        .stCheckbox label {
            color: #fafafa !important;
        }
        .stCheckbox label p {
            color: #fafafa !important;
        }
        .stCheckbox label div[data-testid="stMarkdownContainer"] {
            color: #fafafa !important;
        }
        .stCheckbox label div[data-testid="stMarkdownContainer"] p {
            color: #fafafa !important;
        }
        /* Interruptor do checkbox no tema escuro */
        .stCheckbox input[type="checkbox"] {
            accent-color: #1f77b4 !important;
        }
        </style>
        """, unsafe_allow_html=True)
    else:
        # Modo claro - aplicar CSS simples para tons de cinza
        st.markdown("""
        <style>
        /* CSS simples para tema claro com tons de cinza */
        .stApp {
            background-color: #e8eaed !important;
        }
        .main .block-container {
            background-color: #e8eaed !important;
        }
        .stSidebar {
            background-color: #f1f3f4 !important;
        }
        .stSidebar .sidebar-content {
            background-color: #f1f3f4 !important;
        }
        /* CSS para tornar elementos claros no tema claro */
        .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] input {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] input {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stTextInput input {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stCheckbox label {
            color: #262730 !important;
        }
        .stTabs button {
            color: #262730 !important;
        }
        .stMarkdown {
            color: #262730 !important;
        }
        .stMarkdown p {
            color: #262730 !important;
        }
        .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4, .stMarkdown h5, .stMarkdown h6 {
            color: #262730 !important;
        }
        /* Botões claros no tema claro */
        .stButton button {
            background-color: #ffffff !important;
            color: #262730 !important;
            border: 1px solid #d1d5db !important;
        }
        .stButton button:hover {
            background-color: #f9fafb !important;
            color: #262730 !important;
        }
        /* Sidebar - textos pretos */
        .stSidebar .stMarkdown {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown p {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown h1, .stSidebar .stMarkdown h2, .stSidebar .stMarkdown h3, 
        .stSidebar .stMarkdown h4, .stSidebar .stMarkdown h5, .stSidebar .stMarkdown h6 {
            color: #262730 !important;
        }
        .stSidebar .stHeader {
            color: #262730 !important;
        }
        .stSidebar .stSubheader {
            color: #262730 !important;
        }
        /* Labels dos campos na sidebar */
        .stSidebar .stSelectbox label {
            color: #262730 !important;
        }
        .stSidebar .stDateInput label {
            color: #262730 !important;
        }
        .stSidebar .stTextInput label {
            color: #262730 !important;
        }
        /* Tabs do Gerenciar Vendedores */
        .stSidebar .stTabs button {
            color: #262730 !important;
        }
        .stSidebar .stTabs button[aria-selected="true"] {
            color: #262730 !important;
        }
        .stSidebar .stTabs button[aria-selected="false"] {
            color: #262730 !important;
        }
        .stSidebar .stTabs button span {
            color: #262730 !important;
        }
        .stSidebar .stTabs button div {
            color: #262730 !important;
        }
        .stSidebar .stTabs button * {
            color: #262730 !important;
        }
        /* Elementos específicos que ainda estão pretos no tema claro */
        /* Seção Tema */
        .stSidebar .stMarkdown h3 {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown h4 {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown h5 {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown h6 {
            color: #262730 !important;
        }
        /* Interruptor/Toggle */
        .stSidebar .stToggle {
            background-color: #ffffff !important;
            border: 1px solid #d1d5db !important;
        }
        .stSidebar .stToggle button {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSidebar .stToggle label {
            color: #262730 !important;
        }
        .stSidebar .stToggle label p {
            color: #262730 !important;
        }
        .stSidebar .stToggle label span {
            color: #262730 !important;
        }
        /* Calendário/Popup do DateInput */
        .stDateInput .stDateInput > div > div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput .stDateInput > div > div > div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        /* Dropdown do Selectbox */
        .stSelectbox .stSelectbox > div > div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox .stSelectbox > div > div > div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        /* Popups e modais */
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] div:hover {
            background-color: #f9fafb !important;
            color: #262730 !important;
        }
        /* Calendário popup */
        .stDateInput div[data-baseweb="input"] div[role="dialog"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] div[role="dialog"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        /* Elementos específicos do Streamlit que podem estar pretos */
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"] div:hover {
            background-color: #f9fafb !important;
            color: #262730 !important;
        }
        .stApp .stDateInput div[data-baseweb="input"] div[role="dialog"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stApp .stDateInput div[data-baseweb="input"] div[role="dialog"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        /* CSS mais específico para garantir que funcione */
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"],
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"] *,
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"] div,
        .stApp .stSelectbox div[data-baseweb="select"] div[role="listbox"] span {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stApp .stDateInput div[data-baseweb="input"] div[role="dialog"],
        .stApp .stDateInput div[data-baseweb="input"] div[role="dialog"] *,
        .stApp .stDateInput div[data-baseweb="input"] div[role="dialog"] div,
        .stApp .stDateInput div[data-baseweb="input"] div[role="dialog"] span {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        /* CSS para calendário (date picker) no tema claro */
        div[data-baseweb="popover"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        div[data-baseweb="calendar"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        div[data-baseweb="calendar"] * {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        div[data-baseweb="calendar"] button {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        div[data-baseweb="calendar"] button:hover {
            background-color: #f8f9fa !important;
            color: #262730 !important;
        }
        div[data-baseweb="calendar"] div[role="gridcell"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        div[data-baseweb="calendar"] div[role="gridcell"]:hover {
            background-color: #f8f9fa !important;
            color: #262730 !important;
        }
        /* CSS para dropdown do selectbox no tema claro */
        ul[data-testid="stSelectboxVirtualDropdown"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li:hover {
            background-color: #f8f9fa !important;
            color: #262730 !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] li[aria-selected="true"] {
            background-color: #f8f9fa !important;
            color: #262730 !important;
        }
        ul[data-testid="stSelectboxVirtualDropdown"] * {
            background-color: transparent !important;
            color: #262730 !important;
        }
        /* CSS para checkbox/toggle no tema claro */
        .stCheckbox label {
            color: #262730 !important;
        }
        .stCheckbox label p {
            color: #262730 !important;
        }
        .stCheckbox label div[data-testid="stMarkdownContainer"] {
            color: #262730 !important;
        }
        .stCheckbox label div[data-testid="stMarkdownContainer"] p {
            color: #262730 !important;
        }
        /* Interruptor (fundo do switch) no tema claro */
        .stCheckbox label > div:first-child {
            background-color: #4a5568 !important;
        }
        /* Bolinha do switch no tema claro */
        .stCheckbox label > div:first-child > div {
            background-color: #ffffff !important;
        }
        </style>
        <script>
        // JavaScript para forçar mudanças no tema claro
        function forceLightTheme() {
            // Detectar se estamos no tema claro
            const appElement = document.querySelector('.stApp');
            if (appElement && appElement.style.backgroundColor.includes('e8eaed')) {
                
                // Forçar textos pretos na sidebar
                const sidebarTexts = document.querySelectorAll('.stSidebar h1, .stSidebar h2, .stSidebar h3, .stSidebar h4, .stSidebar h5, .stSidebar h6, .stSidebar .stMarkdown, .stSidebar .stMarkdown p');
                sidebarTexts.forEach(el => {
                    el.style.color = '#262730';
                });
                
                // Forçar botões claros
                const buttons = document.querySelectorAll('.stButton button');
                buttons.forEach(btn => {
                    btn.style.backgroundColor = '#ffffff';
                    btn.style.color = '#262730';
                    btn.style.border = '1px solid #d1d5db';
                });
                
                // Forçar toggle claro
                const toggles = document.querySelectorAll('.stToggle, .stToggle button, .stToggle label');
                toggles.forEach(toggle => {
                    toggle.style.backgroundColor = '#ffffff';
                    toggle.style.color = '#262730';
                    toggle.style.border = '1px solid #d1d5db';
                });
                
                // Forçar dropdowns claros
                const dropdowns = document.querySelectorAll('.stSelectbox div[data-baseweb="select"]');
                dropdowns.forEach(dropdown => {
                    dropdown.style.backgroundColor = '#ffffff';
                    dropdown.style.color = '#262730';
                });
                
                // Forçar inputs claros
                const inputs = document.querySelectorAll('.stDateInput div[data-baseweb="input"], .stTextInput input');
                inputs.forEach(input => {
                    input.style.backgroundColor = '#ffffff';
                    input.style.color = '#262730';
                });
                
                // Forçar tabs claros
                const tabs = document.querySelectorAll('.stTabs button');
                tabs.forEach(tab => {
                    tab.style.color = '#262730';
                });
                
                // Forçar popups/dropdowns claros
                const popups = document.querySelectorAll('[role="listbox"], [role="dialog"]');
                popups.forEach(popup => {
                    popup.style.backgroundColor = '#ffffff';
                    popup.style.color = '#262730';
                });
                
                // Forçar elementos filhos dos popups
                const popupChildren = document.querySelectorAll('[role="listbox"] *, [role="dialog"] *');
                popupChildren.forEach(child => {
                    child.style.backgroundColor = '#ffffff';
                    child.style.color = '#262730';
                });
            }
        }
        
        // Executar após carregamento
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', forceLightTheme);
        } else {
            forceLightTheme();
        }
        
        // Executar em intervalos para garantir aplicação
        setTimeout(forceLightTheme, 100);
        setTimeout(forceLightTheme, 500);
        setTimeout(forceLightTheme, 1000);
        setTimeout(forceLightTheme, 2000);
        
        // Observar mudanças no DOM
        const observer = new MutationObserver(forceLightTheme);
        observer.observe(document.body, { childList: true, subtree: true });
        </script>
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

# Função para criar métricas customizadas com cores específicas
def create_custom_metric(label, value, icon="📊"):
    """Cria uma métrica customizada com HTML"""
    theme = st.session_state.get('theme', 'light')
    
    if theme == 'dark':
        # Tema escuro - texto claro
        value_color = "#fafafa"
        label_color = "#fafafa"
    else:
        # Tema claro - números pretos, labels escuros
        value_color = "#262730"
        label_color = "#262730"
    
    metric_html = f"""
    <div style="
        background-color: transparent;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
        margin: 0.5rem 0;
    ">
        <div style="
            font-size: 2rem;
            font-weight: bold;
            color: {value_color};
            margin-bottom: 0.5rem;
        ">
            {value}
        </div>
        <div style="
            font-size: 0.9rem;
            color: {label_color};
            font-weight: 500;
        ">
            {icon} {label}
        </div>
    </div>
    """
    return metric_html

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
    
    # Definir cores baseadas no tema
    theme_color = "#262730" if st.session_state.get('theme', 'light') == 'light' else "#fafafa"
    
    st.markdown(f"""
    <h1 style="color: {theme_color}; margin-bottom: 1rem;">📊 Dashboard de Vendas</h1>
    """, unsafe_allow_html=True)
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
    st.sidebar.markdown(f"""
    <div style="color: {theme_color}; font-weight: bold; margin-bottom: 1rem;">🌙 Tema</div>
    """, unsafe_allow_html=True)
    
    # Aplicar CSS condicional baseado no tema
    if st.session_state.get('theme', 'light') == 'light':
        st.sidebar.markdown("""
        <style>
        /* CSS para tema claro - textos escuros */
        .stToggle label {
            color: #262730 !important;
        }
        .stToggle label p {
            color: #262730 !important;
        }
        .stToggle label span {
            color: #262730 !important;
        }
        .stToggle label * {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown p {
            color: #262730 !important;
        }
        .stSidebar .stMarkdown h1, .stSidebar .stMarkdown h2, .stSidebar .stMarkdown h3, 
        .stSidebar .stMarkdown h4, .stSidebar .stMarkdown h5, .stSidebar .stMarkdown h6 {
            color: #262730 !important;
        }
        .stButton > button {
            background-color: #ffffff !important;
            color: #262730 !important;
            border: 1px solid #d1d5db !important;
        }
        .stButton > button:hover {
            background-color: #f9fafb !important;
            color: #262730 !important;
        }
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
        /* Menus suspensos - tema claro */
        .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] input {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] div:hover {
            background-color: #f9fafb !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] input {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] div[role="dialog"] {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        .stDateInput div[data-baseweb="input"] div[role="dialog"] div {
            background-color: #ffffff !important;
            color: #262730 !important;
        }
        </style>
        <script>
        // JavaScript para forçar menus suspensos no tema claro
        function forceDropdownColors() {
            if (document.querySelector('.stApp').style.backgroundColor.includes('e8eaed')) {
                // Forçar cores nos dropdowns
                const dropdowns = document.querySelectorAll('.stSelectbox div[data-baseweb="select"]');
                dropdowns.forEach(dropdown => {
                    dropdown.style.backgroundColor = '#ffffff';
                    dropdown.style.color = '#262730';
                });
                
                // Forçar cores nos inputs dos dropdowns
                const inputs = document.querySelectorAll('.stSelectbox div[data-baseweb="select"] input');
                inputs.forEach(input => {
                    input.style.backgroundColor = '#ffffff';
                    input.style.color = '#262730';
                });
                
                // Forçar cores nas listas suspensas
                const listboxes = document.querySelectorAll('.stSelectbox div[data-baseweb="select"] div[role="listbox"]');
                listboxes.forEach(listbox => {
                    listbox.style.backgroundColor = '#ffffff';
                    listbox.style.color = '#262730';
                });
                
                // Forçar cores nos itens das listas
                const items = document.querySelectorAll('.stSelectbox div[data-baseweb="select"] div[role="listbox"] div');
                items.forEach(item => {
                    item.style.backgroundColor = '#ffffff';
                    item.style.color = '#262730';
                });
                
                // Forçar cores nos calendários
                const calendars = document.querySelectorAll('.stDateInput div[data-baseweb="input"]');
                calendars.forEach(calendar => {
                    calendar.style.backgroundColor = '#ffffff';
                    calendar.style.color = '#262730';
                });
                
                // Forçar cores nos inputs dos calendários
                const calendarInputs = document.querySelectorAll('.stDateInput div[data-baseweb="input"] input');
                calendarInputs.forEach(input => {
                    input.style.backgroundColor = '#ffffff';
                    input.style.color = '#262730';
                });
            }
        }
        
        // Executar após carregamento
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', forceDropdownColors);
        } else {
            forceDropdownColors();
        }
        
        // Executar em intervalos
        setTimeout(forceDropdownColors, 100);
        setTimeout(forceDropdownColors, 500);
        setTimeout(forceDropdownColors, 1000);
        
        // Observar mudanças no DOM
        const observer = new MutationObserver(forceDropdownColors);
        observer.observe(document.body, { childList: true, subtree: true });
        
        // Função mais agressiva para forçar cores no tema claro
        function forceAllLightThemeColors() {
            if (document.querySelector('.stApp').style.backgroundColor.includes('e8eaed')) {
                
                // 1. Forçar cores nos gráficos Plotly
                const plotlyElements = document.querySelectorAll('.js-plotly-plot');
                plotlyElements.forEach(plot => {
                    // Forçar cores nos títulos dos eixos
                    const xAxisTitle = plot.querySelector('.xtitle');
                    if (xAxisTitle) {
                        xAxisTitle.style.fill = '#262730';
                        xAxisTitle.style.color = '#262730';
                    }
                    const yAxisTitle = plot.querySelector('.ytitle');
                    if (yAxisTitle) {
                        yAxisTitle.style.fill = '#262730';
                        yAxisTitle.style.color = '#262730';
                    }
                    
                    // Forçar cores nos ticks dos eixos
                    const ticks = plot.querySelectorAll('.xtick text, .ytick text');
                    ticks.forEach(tick => {
                        tick.style.fill = '#262730';
                        tick.style.color = '#262730';
                    });
                    
                    // Forçar cores nos títulos dos gráficos
                    const titles = plot.querySelectorAll('.gtitle');
                    titles.forEach(title => {
                        title.style.fill = '#262730';
                        title.style.color = '#262730';
                    });
                });
                
                // 2. Forçar cores na tabela de detalhamento
                const tables = document.querySelectorAll('.stDataFrame table');
                tables.forEach(table => {
                    table.style.backgroundColor = '#ffffff';
                    table.style.color = '#262730';
                    
                    // Cabeçalhos
                    const headers = table.querySelectorAll('th');
                    headers.forEach(header => {
                        header.style.backgroundColor = '#f8f9fa';
                        header.style.color = '#262730';
                    });
                    
                    // Células
                    const cells = table.querySelectorAll('td');
                    cells.forEach(cell => {
                        cell.style.backgroundColor = '#ffffff';
                        cell.style.color = '#262730';
                    });
                });
                
                // 3. Forçar cores nos menus suspensos - abordagem mais agressiva
                const allSelectboxes = document.querySelectorAll('.stSelectbox');
                allSelectboxes.forEach(selectbox => {
                    const elements = selectbox.querySelectorAll('*');
                    elements.forEach(el => {
                        el.style.backgroundColor = '#ffffff';
                        el.style.color = '#262730';
                    });
                });
                
                const allDateInputs = document.querySelectorAll('.stDateInput');
                allDateInputs.forEach(dateInput => {
                    const elements = dateInput.querySelectorAll('*');
                    elements.forEach(el => {
                        el.style.backgroundColor = '#ffffff';
                        el.style.color = '#262730';
                    });
                });
                
                // 4. Forçar cores em todos os elementos de texto
                const allTextElements = document.querySelectorAll('.stApp *');
                allTextElements.forEach(el => {
                    if (el.tagName && ['H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'P', 'SPAN', 'DIV'].includes(el.tagName)) {
                        if (!el.closest('.stButton') && !el.closest('.stToggle')) {
                            el.style.color = '#262730';
                        }
                    }
                });
            }
        }
        
        // Executar função agressiva
        setTimeout(forceAllLightThemeColors, 100);
        setTimeout(forceAllLightThemeColors, 500);
        setTimeout(forceAllLightThemeColors, 1000);
        setTimeout(forceAllLightThemeColors, 2000);
        
        // Observar mudanças para executar função agressiva
        const aggressiveObserver = new MutationObserver(forceAllLightThemeColors);
        aggressiveObserver.observe(document.body, { childList: true, subtree: true });
        </script>
        """, unsafe_allow_html=True)
    else:
        st.sidebar.markdown("""
        <style>
        /* CSS para tema escuro - textos claros */
        .stToggle label {
            color: #fafafa !important;
        }
        .stToggle label p {
            color: #fafafa !important;
        }
        .stToggle label span {
            color: #fafafa !important;
        }
        .stToggle label * {
            color: #fafafa !important;
        }
        .stSidebar .stMarkdown {
            color: #fafafa !important;
        }
        .stSidebar .stMarkdown p {
            color: #fafafa !important;
        }
        .stSidebar .stMarkdown h1, .stSidebar .stMarkdown h2, .stSidebar .stMarkdown h3, 
        .stSidebar .stMarkdown h4, .stSidebar .stMarkdown h5, .stSidebar .stMarkdown h6 {
            color: #fafafa !important;
        }
        .stButton > button {
            background-color: #262730 !important;
            color: #fafafa !important;
            border: 1px solid #404040 !important;
        }
        .stButton > button:hover {
            background-color: #404040 !important;
            color: #fafafa !important;
        }
        .stTabs button {
            color: #fafafa !important;
        }
        .stTabs button[aria-selected="true"] {
            color: #fafafa !important;
        }
        .stTabs button[aria-selected="false"] {
            color: #fafafa !important;
        }
        .stTabs button span {
            color: #fafafa !important;
        }
        .stTabs button div {
            color: #fafafa !important;
        }
        .stTabs button * {
            color: #fafafa !important;
        }
        /* Menus suspensos - tema escuro */
        .stSelectbox div[data-baseweb="select"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stSelectbox div[data-baseweb="select"] input {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stSelectbox div[data-baseweb="select"] div {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] div {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stSelectbox div[data-baseweb="select"] div[role="listbox"] div:hover {
            background-color: #404040 !important;
            color: #fafafa !important;
        }
        .stDateInput div[data-baseweb="input"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stDateInput div[data-baseweb="input"] input {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stDateInput div[data-baseweb="input"] div[role="dialog"] {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        .stDateInput div[data-baseweb="input"] div[role="dialog"] div {
            background-color: #262730 !important;
            color: #fafafa !important;
        }
        </style>
        """, unsafe_allow_html=True)
    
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
    st.sidebar.markdown(f"""
    <div style="color: {theme_color}; font-weight: bold; margin-bottom: 1rem;">🔍 Filtros</div>
    """, unsafe_allow_html=True)
    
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
            format="DD/MM/YYYY",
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
    st.sidebar.markdown(f"""
    <div style="color: {theme_color}; font-weight: bold; margin-bottom: 1rem;">🔄 Atualizar Dados</div>
    """, unsafe_allow_html=True)
    
    if st.sidebar.button("📈 Atualizar Vendas"):
        st.session_state.show_vendas_upload = True
    
    # Seção de gerenciamento de vendedores
    st.sidebar.markdown(f"""
    <div style="color: {theme_color}; font-weight: bold; margin-bottom: 1rem;">👥 Gerenciar Vendedores</div>
    """, unsafe_allow_html=True)
    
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
        titulo_resumo = criar_titulo_resumo()
        st.markdown(f"""
        <h2 style="color: {theme_color}; margin-bottom: 1rem;">{titulo_resumo}</h2>
        """, unsafe_allow_html=True)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            total_vendas = vendas_filtradas['VR. LIQ.'].sum()
            st.markdown(create_custom_metric("Total de Vendas", f"R$ {total_vendas:,.2f}", "💰"), unsafe_allow_html=True)
        
        with col2:
            num_vendas = len(vendas_filtradas)
            st.markdown(create_custom_metric("Número de Vendas", f"{num_vendas:,}", "📊"), unsafe_allow_html=True)
        
        with col3:
            ticket_medio = total_vendas / num_vendas if num_vendas > 0 else 0
            st.markdown(create_custom_metric("Ticket Médio", f"R$ {ticket_medio:,.2f}", "🎯"), unsafe_allow_html=True)
        
        with col4:
            vendedores_unicos = vendas_filtradas['VEND.'].nunique()
            st.markdown(create_custom_metric("Vendedores Ativos", f"{vendedores_unicos}", "👥"), unsafe_allow_html=True)
        
        with col5:
            total_desconto = (vendas_filtradas['VR. BRUTO'] - vendas_filtradas['VR. LIQ.']).sum()
            st.markdown(create_custom_metric("Total de Descontos", f"R$ {total_desconto:,.2f}", "💸"), unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Gráficos
        col1, col2 = st.columns(2)
        
        with col1:
            chart_title_color = "#262730" if st.session_state.get('theme', 'light') == 'light' else "#fafafa"
            st.markdown(f"""
            <h3 style="color: {chart_title_color}; margin-bottom: 1rem;">📊 Vendas por Vendedor</h3>
            """, unsafe_allow_html=True)
            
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
                
                # Aplicar cores baseadas no tema
                if st.session_state.get('theme', 'light') == 'light':
                    fig_vendedor.update_layout(
                        xaxis_tickangle=-45,
                        font_color='#262730',
                        title_font_color='#262730',
                        xaxis=dict(
                            color='#262730',
                            tickfont=dict(color='#262730'),
                        ),
                        yaxis=dict(
                            color='#262730',
                            tickfont=dict(color='#262730'),
                        ),
                        plot_bgcolor='#ffffff',
                        paper_bgcolor='#ffffff'
                    )
                    # Forçar cores nos elementos do gráfico
                    fig_vendedor.update_traces(
                        textfont_color='#262730',
                        marker_color='#1f77b4'
                    )
                else:
                    fig_vendedor.update_layout(
                        xaxis_tickangle=-45,
                        font_color='#fafafa',
                        title_font_color='#fafafa',
                        xaxis=dict(
                            color='#fafafa',
                            tickfont=dict(color='#fafafa'),
                        ),
                        yaxis=dict(
                            color='#fafafa',
                            tickfont=dict(color='#fafafa'),
                        ),
                        plot_bgcolor='#0e1117',
                        paper_bgcolor='#0e1117'
                    )
                    # Forçar cores nos elementos do gráfico
                    fig_vendedor.update_traces(
                        textfont_color='#fafafa',
                        marker_color='#1f77b4'
                    )
                st.plotly_chart(fig_vendedor, config={'displayModeBar': False, 'responsive': True})
        
        with col2:
            st.markdown(f"""
            <h3 style="color: {chart_title_color}; margin-bottom: 1rem;">📈 Vendas por Data</h3>
            """, unsafe_allow_html=True)
            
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
                
                # Aplicar cores baseadas no tema
                if st.session_state.get('theme', 'light') == 'light':
                    fig_data.update_layout(
                        font_color='#262730',
                        title_font_color='#262730',
                        xaxis=dict(
                            color='#262730',
                            tickfont=dict(color='#262730'),
                        ),
                        yaxis=dict(
                            color='#262730',
                            tickfont=dict(color='#262730'),
                        ),
                        plot_bgcolor='#ffffff',
                        paper_bgcolor='#ffffff'
                    )
                    # Forçar cores nos elementos do gráfico
                    fig_data.update_traces(
                        textfont_color='#262730',
                        line_color='#1f77b4'
                    )
                else:
                    fig_data.update_layout(
                        font_color='#fafafa',
                        title_font_color='#fafafa',
                        xaxis=dict(
                            color='#fafafa',
                            tickfont=dict(color='#fafafa'),
                        ),
                        yaxis=dict(
                            color='#fafafa',
                            tickfont=dict(color='#fafafa'),
                        ),
                        plot_bgcolor='#0e1117',
                        paper_bgcolor='#0e1117'
                    )
                    # Forçar cores nos elementos do gráfico
                    fig_data.update_traces(
                        textfont_color='#fafafa',
                        line_color='#1f77b4'
                    )
                st.plotly_chart(fig_data, config={'displayModeBar': False, 'responsive': True})
        
        
        # Tabela detalhada
        st.markdown(f"""
        <h3 style="color: {chart_title_color}; margin-bottom: 1rem;">📋 Detalhamento das Vendas</h3>
        """, unsafe_allow_html=True)
        
        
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
        
        # Criar tabela HTML customizada para controle total de cores
        theme = st.session_state.get('theme', 'light')
        
        if theme == 'light':
            # Cores para tema claro
            table_bg = '#ffffff'
            header_bg = '#f8f9fa'
            text_color = '#262730'
            border_color = '#d1d5db'
        else:
            # Cores para tema escuro
            table_bg = '#0e1117'
            header_bg = '#262730'
            text_color = '#fafafa'
            border_color = '#404040'
        
        # Gerar HTML da tabela
        html_table = f"""
        <style>
        .custom-table {{
            width: 100%;
            border-collapse: collapse;
            background-color: {table_bg};
            color: {text_color};
            font-size: 14px;
        }}
        .custom-table th {{
            background-color: {header_bg};
            color: {text_color};
            padding: 12px;
            text-align: left;
            border: 1px solid {border_color};
            font-weight: 600;
            position: sticky;
            top: 0;
            z-index: 10;
        }}
        .custom-table td {{
            background-color: {table_bg};
            color: {text_color};
            padding: 10px 12px;
            border: 1px solid {border_color};
        }}
        .custom-table tr:hover td {{
            background-color: {header_bg};
        }}
        .table-container {{
            max-height: 600px;
            overflow-y: auto;
            overflow-x: auto;
            border: 1px solid {border_color};
            border-radius: 4px;
        }}
        </style>
        <div class="table-container">
        <table class="custom-table">
        <thead>
        <tr>
        """
        
        # Adicionar cabeçalhos
        for col in vendas_display.columns:
            html_table += f"<th>{col}</th>"
        
        html_table += """
        </tr>
        </thead>
        <tbody>
        """
        
        # Adicionar linhas
        for _, row in vendas_display.iterrows():
            html_table += "<tr>"
            for col in vendas_display.columns:
                html_table += f"<td>{row[col]}</td>"
            html_table += "</tr>"
        
        html_table += """
        </tbody>
        </table>
        </div>
        """
        
        st.markdown(html_table, unsafe_allow_html=True)
        
    else:
        st.warning("Nenhuma venda encontrada para os filtros selecionados.")
    
    # Rodapé
    st.markdown("---")

if __name__ == "__main__":
    main()
