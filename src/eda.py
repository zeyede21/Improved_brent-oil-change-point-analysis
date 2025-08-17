# src/eda.py
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from statsmodels.tsa.stattools import adfuller

def plot_price_series(df):
    plt.figure(figsize=(14,6))
    plt.plot(df['date'], df['price'], color='blue')
    plt.title("Brent Oil Price (USD/barrel)")
    plt.xlabel("Year")
    plt.ylabel("Price")
    plt.grid(True)
    plt.show()

def compute_log_returns(df):
    df['log_return'] = np.log(df['price'] / df['price'].shift(1))
    return df.dropna()

def plot_log_returns(df):
    plt.figure(figsize=(14,6))
    plt.plot(df['date'], df['log_return'], color='orange')
    plt.title("Log Returns of Brent Oil Price")
    plt.xlabel("Year")
    plt.ylabel("Log Return")
    plt.grid(True)
    plt.show()

def adf_test(series, title=''):
    """
    Perform Augmented Dickey-Fuller test for stationarity
    """
    print(f'Augmented Dickey-Fuller Test: {title}')
    result = adfuller(series.dropna(), autolag='AIC')
    labels = ['ADF Statistic','p-value','# Lags Used','Number of Observations Used']
    out = dict(zip(labels, result[0:4]))
    for key,val in out.items():
        print(f"{key} : {val}")
    for key,val in result[4].items():
        print('Critical Value:')
        print(f'   {key}, {val}')
