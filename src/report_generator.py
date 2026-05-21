import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from src.risk_calculator import monte_carlo


def plot_prices(prices: pd.DataFrame, save_path: str = None):
    """Plota evolução dos preços normalizados (base 100)."""
    normalized = (prices / prices.iloc[0]) * 100

    fig, ax = plt.subplots(figsize=(12, 5))
    for col in normalized.columns:
        ax.plot(normalized.index, normalized[col], label=col)

    ax.set_title("Evolução dos Ativos (base 100)")
    ax.set_xlabel("Data")
    ax.set_ylabel("Valor (base 100)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path)
        print(f"Gráfico salvo em: {save_path}")
    else:
        plt.show()


def plot_monte_carlo(prices: pd.DataFrame, save_path: str = None):
    """Plota simulações de Monte Carlo para cada ativo."""
    results = monte_carlo(prices)
    n = len(results)

    fig, axes = plt.subplots(1, n, figsize=(7 * n, 5))
    if n == 1:
        axes = [axes]

    for ax, (ticker, data) in zip(axes, results.items()):
        sim = data["simulations"]
        ax.plot(sim[:, :100], alpha=0.05, color="steelblue")
        ax.axhline(data["mean_final"], color="green", linestyle="--", label=f"Média: R${data['mean_final']:.2f}")
        ax.axhline(data["p10"], color="red", linestyle="--", label=f"P10: R${data['p10']:.2f}")
        ax.axhline(data["p90"], color="blue", linestyle="--", label=f"P90: R${data['p90']:.2f}")
        ax.set_title(f"Monte Carlo — {ticker}")
        ax.set_xlabel("Dias")
        ax.set_ylabel("Preço (R$)")
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path)
        print(f"Gráfico salvo em: {save_path}")
    else:
        plt.show()


def export_metrics_csv(metrics: pd.DataFrame, save_path: str = "report_metrics.csv"):
    """Exporta métricas para CSV."""
    metrics.to_csv(save_path)
    print(f"Métricas exportadas para: {save_path}")