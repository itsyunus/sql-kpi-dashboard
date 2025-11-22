import pandas as pd
from pathlib import Path

data_dir = Path('../data')
data_dir.mkdir(parents=True, exist_ok=True)

# Example cleaning for transactions.csv
t_path = data_dir / 'transactions.csv'
if t_path.exists():
    df = pd.read_csv(t_path, parse_dates=['order_date'], dayfirst=True)
    df = df.dropna(subset=['order_id','customer_id','order_date','revenue'])
    df = df[df['revenue'] >= 0]
    df['status'] = df['status'].fillna('Unknown')
    df.to_csv(data_dir / 'transactions_cleaned.csv', index=False)
    print('transactions_cleaned.csv created')
else:
    print('Place transactions.csv into data/ and re-run this script.')
