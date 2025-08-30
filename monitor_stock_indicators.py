from tradingview_ta import TA_Handler, Interval, Exchange
from collections import defaultdict
import pandas as pd
import datetime
import time

tickers = {
    "GOOG": {"exchange":"NASDAQ", "desc":"Alphabet Inc Class C"},
    "META": {"exchange":"NASDAQ", "desc":"Meta Platforms Inc"},
    "AAPL": {"exchange":"NASDAQ", "desc":"Apple Inc"},
    "TSLA": {"exchange":"NASDAQ", "desc":"Tesla Inc"},
    "F": {"exchange":"NYSE", "desc":"Ford Motor Co"},
    "ORCL": {"exchange":"NYSE", "desc":"Oracle Corp"},
    "AXP": {"exchange":"NYSE", "desc":"American Express Co"},
    "V": {"exchange":"NYSE", "desc":"Visa Inc"},
    "MA": {"exchange":"NYSE", "desc":"Mastercard Inc"},
    "PYPL": {"exchange":"NASDAQ", "desc":"PayPal Holdings Inc"},
    "JPM": {"exchange":"NYSE", "desc":"JPMorgan Chase & Co"},
    "BAC": {"exchange":"NYSE", "desc":"Bank of America Corp"},
    "WFC": {"exchange":"NYSE", "desc":"Wells Fargo & Co"},
    "TXN": {"exchange":"NASDAQ", "desc":"Texas Instruments Inc"},
    "NFLX": {"exchange":"NASDAQ", "desc":"Netflix Inc"},
    "WBD": {"exchange":"NASDAQ", "desc":"Warner Bros Discovery Inc"},
    "INTC": {"exchange":"NASDAQ", "desc":"Intel Corp"},
    "QCOM": {"exchange":"NASDAQ", "desc":"Qualcomm Inc"},
    "AMD": {"exchange":"NASDAQ", "desc":"Advanced Micro Devices"},
    "JNJ": {"exchange":"NYSE", "desc":"Johnson and Johnson"},
    "DIS": {"exchange":"NYSE", "desc":"Walt Disney Co"},
    "MCD": {"exchange":"NYSE", "desc":"McDonald's Corp"},
    "SBUX": {"exchange":"NASDAQ", "desc":"Starbucks Corp"},
    "DPZ": {"exchange":"NASDAQ", "desc":"Domino's Pizza Inc"},
    "KO": {"exchange":"NYSE", "desc":"Coca-Cola Co"},
    "MSFT": {"exchange":"NASDAQ", "desc":"Microsoft Corp"},
    "T": {"exchange":"NYSE", "desc":"AT&T Inc"},
    "TMUS": {"exchange":"NASDAQ", "desc":"T-Mobile Us Inc"},
    "CMCSA": {"exchange":"NASDAQ", "desc":"Comcast Corp"},
    "VZ": {"exchange":"NYSE", "desc":"Verizon Communications Inc"},
    "CHTR": {"exchange":"NASDAQ", "desc":"Charter Communications Inc"},
    "IBM": {"exchange":"NYSE", "desc":"International Business Machines Corp"},
    "AMZN": {"exchange":"NASDAQ", "desc":"Amazon.com Inc"},
    "WMT": {"exchange":"NYSE", "desc":"Walmart Inc"},
    "UNH": {"exchange":"NYSE", "desc":"UnitedHealth Group Inc"},
    "NVDA": {"exchange":"NASDAQ", "desc":"Nvidia Corp"},
    "BA": {"exchange":"NYSE", "desc":"Boeing Co"},
    "SOXL": {"exchange":"AMEX", "desc":"Direxion Daily Semiconductor Bull 3X Shares"},
    "TQQQ": {"exchange":"NASDAQ", "desc":"ProShares UltraPro QQQ"},
    "COST": {"exchange":"NASDAQ", "desc":"Costco Wholesale Corp"},
    "CRCL": {"exchange":"NYSE", "desc":"Circle Internet Group Inc"},
    "PLTR": {"exchange":"NASDAQ", "desc":"Palantir Technologies Inc"},
    "SMR": {"exchange":"NYSE", "desc":"Nuscale Power Corp"},
    "IONQ": {"exchange":"NYSE", "desc":"IONQ Inc"},
    "RGTI": {"exchange":"NASDAQ", "desc":"Rigetti Computing Inc"},
    "WBTN": {"exchange":"NASDAQ", "desc":"Webtoon Entertainment Inc"},
    "AVGO": {"exchange":"NASDAQ", "desc":"Broadcom Inc"},
    "MRK": {"exchange":"NYSE", "desc":"Merck and Co Inc"},
    "MU": {"exchange":"NASDAQ", "desc":"Micron Technology Inc"},
    "ACN": {"exchange":"NYSE", "desc":"Accenture Plc"},
    "DELL": {"exchange":"NYSE", "desc":"Dell Technologies Inc"},
    "CSCO": {"exchange":"NASDAQ", "desc":"Cisco Systems Inc"},
    "HPQ": {"exchange":"NYSE", "desc":"HP Inc"},
    "PEP": {"exchange":"NASDAQ", "desc":"PepsiCo Inc"},
    "KDP": {"exchange":"NASDAQ", "desc":"Keurig Dr Pepper Inc"},
    "LLY": {"exchange":"NYSE", "desc":"Eli Lilly and Co"},
    "PFE": {"exchange":"NYSE", "desc":"Pfizer Inc"},
    "AMGN": {"exchange":"NASDAQ", "desc":"Amgen Inc"},
    "XOM": {"exchange":"NYSE", "desc":"Exxon Mobil Corp"},
    "CVX": {"exchange":"NYSE", "desc":"Chevron Corp"},
    "LIN": {"exchange":"NASDAQ", "desc":"Linde PLC"},
    "UPS": {"exchange":"NYSE", "desc":"United Parcel Services Inc"},
    "FDX": {"exchange":"NYSE", "desc":"FedEx Corp"},
    "UBER": {"exchange":"NYSE", "desc":"Uber Technologies Inc"},
    "ADBE": {"exchange":"NASDAQ", "desc":"Adobe Inc"},
    "MSI": {"exchange":"NYSE", "desc":"Motorola Solutions Inc"},
    "CL": {"exchange":"NYSE", "desc":"Colgate-Palmolive Co"},
    "DAL": {"exchange":"NYSE", "desc":"Delta Air Lines Inc"},
    "UAL": {"exchange":"NASDAQ", "desc":"United Airlines Holdings Inc"},
    "GS": {"exchange":"NYSE", "desc":"Goldman Sachs Group Inc"},
    "MS": {"exchange":"NYSE", "desc":"Morgan Stanley"},
    "HLT": {"exchange":"NYSE", "desc":"Hilton Hotels Corporation Common Stock"},
    "MAR": {"exchange":"NASDAQ", "desc":"Marriott International Inc"},
    "NKE": {"exchange":"NYSE", "desc":"Nike Inc"},
    "ABNB": {"exchange":"NASDAQ", "desc":"Airbnb Inc"},
}


def main():

    dic = defaultdict(list)

    print("\nRunning indicator analysis...\n")
    print(f"\nDelay of {DELAY} seconds required for each ticker ...\n")

    t0 = time.time()
    for ticker in tickers:

        time.sleep(DELAY)
        
        try:
            handler = TA_Handler(
                symbol=ticker,
                screener="america",
                exchange=tickers[ticker]["exchange"],
                interval=Interval.INTERVAL_1_DAY,
                timeout=10
            )

            time.sleep(DELAY)

            analysis = handler.get_analysis()
        except Exception as e:
            print(e, ticker)
            continue

        print(tickers[ticker]["desc"], ticker)

        time.sleep(DELAY)

        dic["ticker"].append(ticker)
        dic["rsi"].append(analysis.indicators.get("RSI"))

    dt = str(datetime.datetime.now())
    dt = dt.split(" ")[0]+"-"+"-".join(dt.split(" ")[1].split(":")[:2])

    df = pd.DataFrame(dic)
    df.sort_values(by="rsi", ascending=True, inplace=True)
    df.to_csv(f"{dt}.csv", index=False)

    print("Time elapsed: ", time.time()-t0)
    return

if __name__=="__main__":

    DELAY = 15

    main()
