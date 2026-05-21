from src.data_fetcher import fetch_data
from src.risk_calculator import calculate_metrics
from src.report_generator import plot_prices, plot_monte_carlo, export_metrics_csv

# Ativos brasileiros — pode trocar à vontade!
TICKERS = ["PETR4.SA", "VALE3.SA", "ITUB4.SA"]
PERIOD = "1y"

if __name__ == "__main__":
    print("=== Portfolio Analyzer ===\n")

    # 1. Busca dados
    prices = fetch_data(TICKERS, period=PERIOD)

    # 2. Calcula métricas
    print("\n--- Métricas de Risco/Retorno ---")
    metrics = calculate_metrics(prices)
    print(metrics.to_string())

    # 3. Exporta CSV
    export_metrics_csv(metrics)

    # 4. Gráficos
    print("\nGerando gráficos...")
    plot_prices(prices)
    plot_monte_carlo(prices)

    print("\n=== Análise concluída! ===")