import yfinance as yf
import pandas as pd
import time


def fetch_data(tickers: list[str], period: str = "1y") -> pd.DataFrame:
    """
    Busca dados históricos de fechamento para uma lista de ativos.
    """
    print(f"Buscando dados para: {tickers}")
    
    frames = {}
    for ticker in tickers:
        try:
            df = yf.download(ticker, period=period, auto_adjust=True, progress=False)
            if not df.empty:
                close = df["Close"]
                if hasattr(close, "squeeze"):
                    close = close.squeeze()
                frames[ticker] = close
                print(f"  ✓ {ticker} carregado")
            else:
                print(f"  ✗ {ticker} sem dados")
        except Exception as e:
            print(f"  ✗ {ticker} erro: {e}")
        time.sleep(2)

    if not frames:
        raise ValueError("Nenhum ativo carregado. Verifique os tickers ou tente mais tarde.")

    close = pd.concat(frames, axis=1)
    close.columns = list(frames.keys())
    close.dropna(how="all", inplace=True)
    print(f"Dados carregados: {close.shape[0]} dias, {close.shape[1]} ativos")
    return close