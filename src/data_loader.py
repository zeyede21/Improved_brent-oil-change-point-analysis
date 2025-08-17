# src/data_loader.py
import pandas as pd

def load_brent_data(filepath: str) -> pd.DataFrame:
    """
    Load Brent oil dataset and convert Date column to datetime.
    """
    df = pd.read_csv(filepath)
    
    # Ensure correct column names
    df.columns = df.columns.str.strip().str.lower()
    
    # Convert date
    df['date'] = pd.to_datetime(df['date'], format="%d-%b-%y", errors="coerce")
    
    # Sort chronologically
    df = df.sort_values('date').reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    df = load_brent_data("data/raw/brent_oil.csv")
    print(df.info())
    print(df.head())
