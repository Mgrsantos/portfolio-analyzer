import pytest
import pandas as pd
import numpy as np
from src.risk_calculator import calculate_returns, calculate_metrics, monte_carlo


@pytest.fixture
def sample_prices():
    """DataFrame simulado com preços de 2 ativos por 100 dias."""
    np.random.seed(42)
    dates = pd.date_range("2024-01-01", periods=100, freq="B")
    data = {
        "PETR4.SA": 50 * (1 + np.random.normal(0.001, 0.02, 100)).cumprod(),
        "VALE3.SA": 80 * (1 + np.random.normal(0.0008, 0.018, 100)).cumprod(),
    }
    return pd.DataFrame(data, index=dates)


def test_calculate_returns_shape(sample_prices):
    """Retornos devem ter uma linha a menos que os preços."""
    returns = calculate_returns(sample_prices)
    assert returns.shape[0] == sample_prices.shape[0] - 1
    assert returns.shape[1] == sample_prices.shape[1]


def test_calculate_returns_values(sample_prices):
    """Retornos não devem conter NaN após dropna."""
    returns = calculate_returns(sample_prices)
    assert not returns.isnull().any().any()


def test_calculate_metrics_columns(sample_prices):
    """Métricas devem conter as 3 colunas esperadas."""
    metrics = calculate_metrics(sample_prices)
    assert "Retorno Anual (%)" in metrics.columns
    assert "Volatilidade Anual (%)" in metrics.columns
    assert "Sharpe Ratio" in metrics.columns


def test_calculate_metrics_index(sample_prices):
    """Índice das métricas deve ser os tickers."""
    metrics = calculate_metrics(sample_prices)
    assert list(metrics.index) == list(sample_prices.columns)


def test_monte_carlo_keys(sample_prices):
    """Monte Carlo deve retornar um resultado por ticker."""
    results = monte_carlo(sample_prices, days=30, simulations=100)
    assert set(results.keys()) == set(sample_prices.columns)


def test_monte_carlo_shape(sample_prices):
    """Simulações devem ter shape (days, simulations)."""
    results = monte_carlo(sample_prices, days=30, simulations=100)
    for ticker, data in results.items():
        assert data["simulations"].shape == (30, 100)


def test_monte_carlo_positive_prices(sample_prices):
    """Preços simulados devem ser sempre positivos."""
    results = monte_carlo(sample_prices, days=30, simulations=100)
    for ticker, data in results.items():
        assert (data["simulations"] > 0).all()