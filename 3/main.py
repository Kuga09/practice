from stock_analyzer import StockAnalyzer

def main():
    analyzer = StockAnalyzer('AAPL.csv')
    analyzer.show()

if __name__ == '__main__':
    main()