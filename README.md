# 📊 Portfolio Analyzer

Ferramenta de análise de risco e retorno para carteiras de ações da B3, com simulação de Monte Carlo e visualizações gráficas.

## 🚀 Funcionalidades

- Busca automática de dados históricos via Yahoo Finance
- Cálculo de retorno anual, volatilidade e Sharpe Ratio
- Simulação de Monte Carlo com 1000 cenários por ativo
- Geração de gráficos interativos
- Exportação de métricas em CSV

## 🛠️ Tecnologias

- Python 3.11
- pandas
- numpy
- matplotlib
- yfinance
- pytest

## ⚙️ Como rodar

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/portfolio-analyzer.git
cd portfolio-analyzer
```

**2. Crie o ambiente virtual**
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
pip install pytest
```

**4. Execute**
```bash
python main.py
```

## 🧪 Testes

```bash
python -m pytest tests/ -v
```

## 📈 Exemplo de saída