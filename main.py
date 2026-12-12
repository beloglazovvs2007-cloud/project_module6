import pandas as pd
from src.reporter import DataFrame

def main():
    data = pd.read_csv("data/payments.csv")
    df = DataFrame()
    df.show_report(data)

if __name__ == '__main__': 
    main()