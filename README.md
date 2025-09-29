# 📊 Dashboard de Vendas

Dashboard interativo para análise de dados de vendas desenvolvido com Python e Streamlit.

## 🚀 Funcionalidades

### 📈 Visualização de Dados
- **Gráficos interativos**: Vendas por vendedor e evolução temporal
- **Métricas em tempo real**: Total de vendas, número de vendas, ticket médio, vendedores ativos e total de descontos
- **Tabela detalhada**: Visualização completa com valores de desconto, ordenada por data decrescente
- **Título dinâmico**: Resumo personalizado com período e vendedores selecionados

### 🎛️ Filtros Inteligentes
- **Filtro por período**: Seleção de datas com período padrão (última semana)
- **Filtro por vendedor**: Lista dinâmica (apenas vendedores com vendas no período)
- **Filtros independentes**: Alterar um filtro não afeta o outro
- **Reset inteligente**: Botão único que reseta para período padrão e "Todos" os vendedores
- **Reset visual**: Gráficos e tabelas voltam ao estado inicial

### 🎨 Interface Personalizada
- **Tema claro/escuro**: Alternância com memorização da preferência
- **Layout consistente**: Mesmo espaçamento e formatação em ambos os modos
- **Contraste otimizado**: Texto legível em ambos os temas
- **URL personalizada**: Acesso via `http://localhost:8502/dashboard-vendas`

### 👥 Gerenciamento de Vendedores
- **Cadastro direto**: Adição de vendedores no dashboard
- **Listagem ordenada**: Vendedores organizados por ID crescente
- **Edição**: Modificação apenas do nome (código não editável)
- **Exclusão**: Remoção com confirmação
- **Reset automático**: Campos limpos ao trocar de aba
- **Filtro automático**: Apenas vendas de vendedores cadastrados são exibidas

### 📁 Atualização de Dados
- **Upload de arquivos**: Interface para substituir `vendas.csv`
- **Validação**: Verificação de formato e estrutura
- **Atualização automática**: Cache limpo e dados recarregados

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Arquivo CSV:
  - `vendas.csv`: Arquivo com dados de vendas

## 🛠️ Instalação

### Linux/Ubuntu/Debian

1. **Clone ou baixe o projeto**

2. **Instale o Python 3 e pip (se necessário):**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv
   ```

3. **Crie e ative o ambiente virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

### Windows

1. **Clone ou baixe o projeto**

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

### macOS

1. **Clone ou baixe o projeto**

2. **Crie e ative o ambiente virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Como usar

1. **Certifique-se de que o arquivo está presente:**
   - `vendas.csv` - dados de vendas

2. **Execute o dashboard:**

   **Linux/macOS:**
   ```bash
   # Ative o ambiente virtual
   source venv/bin/activate
   
   # Execute o dashboard
   streamlit run dashboard.py --server.port 8502 --server.baseUrlPath /dashboard-vendas
   ```

   **Windows:**
   ```bash
   # Ative o ambiente virtual
   venv\Scripts\activate
   
   # Execute o dashboard
   streamlit run dashboard.py --server.port 8502 --server.baseUrlPath /dashboard-vendas
   ```

3. **Acesse no navegador:**
   - URL personalizada: `http://localhost:8502/dashboard-vendas`
   - O dashboard será aberto automaticamente no navegador padrão

## 📊 Estrutura dos arquivos CSV

### vendas.csv
O arquivo deve conter as seguintes colunas:
- `DATA`: Data da venda (formato DD/MM/AAAA)
- `DOCUMENTO`: Número do documento
- `CLIENTE`: Nome do cliente
- `VEND.`: Código do vendedor
- `FORM. PAGTO.`: Forma de pagamento
- `VR. BRUTO`: Valor bruto da venda
- `VR. LIQ.`: Valor líquido da venda

**Nota**: O valor de desconto é calculado automaticamente como `VR. BRUTO - VR. LIQ.`

## 🔧 Funcionalidades Detalhadas

### 🎨 Tema e Interface
- **Seletor de Tema**: Alternância entre modo claro e escuro
- **Memorização**: Preferência salva automaticamente entre sessões
- **Layout Consistente**: Mesmo espaçamento e formatação em ambos os modos
- **Contraste Otimizado**: Texto legível em ambos os temas
- **URL Personalizada**: Acesso via `/dashboard-vendas` na porta 8502

### 🎛️ Sistema de Filtros
- **Filtro por Período**: 
  - Seleção de intervalo de datas
  - Período padrão: última semana
  - Validação automática de datas
- **Filtro por Vendedor**: 
  - Lista dinâmica baseada nas vendas do período
  - Opção "Todos" para visualizar todos os vendedores
  - Apenas vendedores cadastrados aparecem na lista
- **Filtros Independentes**: Alterar um filtro não afeta o outro
- **Reset Inteligente**: 
  - Volta ao período padrão (última semana)
  - Seleciona "Todos" os vendedores
  - Reseta visualmente gráficos e tabelas

### 👥 Gerenciamento de Vendedores
- **Cadastro**: 
  - Adição de código e nome
  - Validação de campos obrigatórios
  - Reset automático após cadastro
- **Listagem**: 
  - Vendedores ordenados por ID crescente
  - Exibição em formato "ID - NOME"
- **Edição**: 
  - Modificação apenas do nome
  - Código não editável (proteção de dados)
  - Reset automático ao trocar de aba
- **Exclusão**: 
  - Confirmação antes da remoção
  - Reset automático ao trocar de aba
- **Filtro Automático**: Apenas vendas de vendedores cadastrados são exibidas

### 📁 Atualização de Dados
- **Upload de Arquivos**: 
  - Interface drag-and-drop
  - Validação de formato CSV
  - Substituição do arquivo atual
- **Atualização Automática**: 
  - Cache limpo automaticamente
  - Dados recarregados em tempo real
  - Interface atualizada instantaneamente

### 📊 Visualizações e Métricas
- **Métricas Principais**: 
  - 💰 Total de Vendas
  - 📊 Número de Vendas
  - 🎯 Ticket Médio
  - 👥 Vendedores Ativos
  - 💸 Total de Descontos
- **Título Dinâmico**: 
  - Período selecionado (formato DD/MM/YYYY - DD/MM/YYYY)
  - Vendedores selecionados (formato inteligente)
- **Gráficos Interativos**: 
  - Gráfico de barras: Vendas por vendedor
  - Gráfico de linha: Evolução temporal das vendas
- **Tabela Detalhada**: 
  - Colunas: Data, Documento, Cliente, Vendedor, Valor Bruto, Valor Desconto, Valor Líquido
  - Ordenação: Data decrescente (mais recente primeiro)
  - Formatação: Datas em DD/MM/YYYY, valores em moeda brasileira

## 🐛 Solução de Problemas

### Erro ao carregar dados
- Verifique se o arquivo `vendas.csv` está na pasta raiz do projeto
- Confirme se o arquivo tem o formato correto (separados por ponto e vírgula)
- Verifique se a codificação do arquivo está correta (Latin-1)
- Confirme se todas as colunas obrigatórias estão presentes

### Erro de dependências
- **Linux**: Certifique-se de que o ambiente virtual está ativado (`source venv/bin/activate`)
- **Windows**: Certifique-se de que o ambiente virtual está ativado (`venv\Scripts\activate`)
- Execute `pip install -r requirements.txt` novamente
- Se houver erro de compilação, tente: `pip install --upgrade pip setuptools wheel`

### Dashboard não abre
- Verifique se a porta 8502 está disponível
- Tente acessar manualmente `http://localhost:8502/dashboard-vendas`
- Verifique se o Streamlit está instalado: `pip list | grep streamlit`

### Problemas de tema/visualização
- Limpe o cache do navegador (Ctrl+F5)
- Verifique se o JavaScript está habilitado
- Tente em modo incógnito/privado

### Erro "streamlit não é reconhecido"
- **Linux**: Use `python3 -m streamlit run dashboard.py`
- **Windows**: Certifique-se de que o ambiente virtual está ativado
- Verifique se o Streamlit está instalado no ambiente virtual correto

## 📝 Notas Importantes

### 🔧 Funcionamento
- O dashboard utiliza cache para melhorar a performance
- Após atualizar o arquivo CSV, o cache é limpo automaticamente
- Os filtros são aplicados em tempo real e são independentes
- O sistema filtra automaticamente apenas vendas de vendedores cadastrados
- A preferência de tema é memorizada entre sessões

### 👥 Gerenciamento de Vendedores
- Vendedores são gerenciados diretamente no dashboard (não precisam de arquivo externo)
- Apenas vendas de vendedores cadastrados são exibidas
- Códigos de vendedores não podem ser editados (proteção de dados)
- Campos são resetados automaticamente ao trocar de aba

### 🎨 Interface
- Layout idêntico em ambos os temas (claro/escuro)
- Contraste otimizado para máxima legibilidade
- URL personalizada para fácil acesso
- Reset visual de gráficos e tabelas

### 📊 Dados
- Valores de desconto calculados automaticamente
- Formatação em moeda brasileira (R$)
- Datas em formato DD/MM/YYYY
- Ordenação por data decrescente (mais recente primeiro)

## 🔄 Atualizações Futuras

- Exportação de relatórios em PDF/Excel
- Mais tipos de gráficos e análises
- Dashboard responsivo para mobile
- Integração com APIs externas
- Relatórios personalizados
- Alertas e notificações
- Backup automático de dados

## 🚀 Scripts Úteis

### Script de Inicialização (Linux/macOS)
Crie um arquivo `iniciar.sh`:
```bash
#!/bin/bash
echo "🚀 Iniciando Dashboard de Vendas..."
echo "📁 Ativando ambiente virtual..."
source venv/bin/activate
echo "🌐 Abrindo dashboard em http://localhost:8502/dashboard-vendas"
streamlit run dashboard.py --server.port 8502 --server.baseUrlPath /dashboard-vendas
```

Torne executável:
```bash
chmod +x iniciar.sh
./iniciar.sh
```

### Script de Inicialização (Windows)
Crie um arquivo `iniciar.bat`:
```batch
@echo off
echo 🚀 Iniciando Dashboard de Vendas...
echo 📁 Ativando ambiente virtual...
call venv\Scripts\activate
echo 🌐 Abrindo dashboard em http://localhost:8502/dashboard-vendas
streamlit run dashboard.py --server.port 8502 --server.baseUrlPath /dashboard-vendas
pause
```

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique a seção "Solução de Problemas" acima
2. Confirme se todas as dependências estão instaladas
3. Verifique se o arquivo `vendas.csv` está no formato correto
4. Teste em modo incógnito/privado do navegador
