import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta

import matplotlib.pyplot as plt

import seaborn as sns
import streamlit as st
st.title("Stock Market Analysis ")
# st.header("Stock Market Analysis and Prediction")
# st.subheader("By: Your Name")
start_date = st.date_input("Start Date", pd.to_datetime("2020-01-01"))
end_date = st.date_input("End Date", pd.to_datetime("today"))
 #symbol = 'AAPL' 
# ticker_symbol = st.text_input("Stock Ticker Symbol", value=symbol)

ticker_symbol = st.selectbox("Select Stock Ticker Symbol", 
                             ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'META', 'NVDA', 'JPM', 'V', 'JNJ'])
ticker_data = yf.Ticker(ticker_symbol)
ticker_df = ticker_data.history(start=start_date, end=end_date)
st.dataframe(ticker_df)
st.line_chart(ticker_df['Close'], use_container_width=True)
st.bar_chart(ticker_df['Volume'], use_container_width=True)
st.write("## Moving Averages")
ticker_df['MA20'] = ticker_df['Close'].rolling(window=20).mean()
ticker_df['MA50'] = ticker_df['Close'].rolling(window=50).mean()
st.line_chart(ticker_df[['Close', 'MA20', 'MA50']], use_container_width=True)
col1, col2 = st.columns(2)
with col1:
    st.write("## Daily Returns")
    ticker_df['Daily Return'] = ticker_df['Close'].pct_change()
    st.line_chart(ticker_df['Daily Return'], use_container_width=True)  
with col2:
    st.write("## Daily Return Distribution")
    fig, ax = plt.subplots()
    sns.histplot(ticker_df['Daily Return'].dropna(), bins=50, ax=ax)
    st.pyplot(fig)
# make some predictions
# For simplicity, we'll use a basic moving average crossover strategy
st.write("## Simple Moving Average Crossover Strategy")
ticker_df['Signal'] = 0
ticker_df['Signal'][20:] = np.where(ticker_df['MA20'][20:] > ticker_df['MA50'][20:], 1, 0)
ticker_df['Position'] = ticker_df['Signal'].diff()
st.line_chart(ticker_df[['Close', 'MA20', 'MA50']], use_container_width=True)
st.write("### Buy/Sell Signals")
buy_signals = ticker_df[ticker_df['Position'] == 1]
sell_signals = ticker_df[ticker_df['Position'] == -1]
fig, ax = plt.subplots()
ax.plot(ticker_df['Close'], label='Close Price', alpha=0.5)
ax.plot(ticker_df['MA20'], label='MA20', alpha=0.5)
ax.plot(ticker_df['MA50'], label='MA50', alpha=0.5)
ax.scatter(buy_signals.index, buy_signals['Close'], label='Buy Signal', marker='^', color='green', alpha=1)
ax.scatter(sell_signals.index, sell_signals['Close'], label='Sell Signal', marker='v', color='red', alpha=1)
ax.set_title(f"{ticker_symbol} Buy/Sell Signals")
ax.legend()
st.pyplot(fig)
st.write("### Note: This is a simplified example for educational purposes only. Do not use this strategy for real trading without further research and validation.")
st.write("### Data Source: Yahoo Finance")
         
