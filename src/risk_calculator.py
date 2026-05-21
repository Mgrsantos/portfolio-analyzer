import numpy as np
import pandas as pd


def calculate_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calcula retornos diários percentuais."""
    return prices.pct_change().dropna()


def calculate_metrics(prices: pd.DataFrame, risk_free_rate: float = 0.1075) -> pd.DataFrame:
    """
    Calcula métricas de risco/retorno para cada ativo.

    :param prices: DataFrame com preços de fechamento
    :param risk_free_rate: taxa livre de risco anual (padrão: Selic ~10.75%)
    :return: DataFrame com métricas por ativo
    """
    returns = calculate_returns(prices)

    annual_return = returns.mean() * 252
    annual_volatility = returns.std() * np.sqrt(252)
    sharpe_ratio = (annual_return - risk_free_rate) / annual_volatility

    metrics = pd.DataFrame({
        "Retorno Anual (%)": (annual_return * 100).round(2),
        "Volatilidade Anual (%)": (annual_volatility * 100).round(2),
        "Sharpe Ratio": sharpe_ratio.round(2)
    })

    return metrics


def monte_carlo(prices: pd.DataFrame, days: int = 252, simulations: int = 1000) -> dict:
    """
    Simulação de Monte Carlo para projetar cenários futuros.

    :param prices: DataFrame com preços de fechamento
    :param days: número de dias a simular
    :param simulations: número de simulações
    :return: dicionário com resultados por ativo
    """
    returns = calculate_returns(prices)
    results = {}

    for ticker in prices.columns:
        mu = returns[ticker].mean()
        sigma = returns[ticker].std()
        last_price = prices[ticker].iloc[-1]

        sim_matrix = np.zeros((days, simulations))
        for s in range(simulations):
            daily = np.random.normal(mu, sigma, days)
            sim_matrix[:, s] = last_price * (1 + daily).cumprod()

        results[ticker] = {
            "simulations": sim_matrix,
            "mean_final": sim_matrix[-1].mean(),
            "p10": np.percentile(sim_matrix[-1], 10),
            "p90": np.percentile(sim_matrix[-1], 90),
            "last_price": last_price
        }

    return results