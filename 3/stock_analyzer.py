import pandas as pd
import mplfinance as mpf
from logger import log_function

class StockAnalyzer:
    def __init__(self, csv_file):
        self.data = pd.read_csv(csv_file, parse_dates=['Date'], index_col='Date')
    
    @log_function
    def show(self):
        mpf.plot(self.data, type='candle', title='Стоимость акций Apple', 
                ylabel='Цена', volume=False, figsize=(12, 6))
        print("График отображен")