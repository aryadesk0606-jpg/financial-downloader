import streamlit as st
import yfinance as yf
import pandas as pd
import io

st.title("🏛️ Financial Statement Downloader")
st.write("Enter a stock ticker to download the last 4 years of financial statements in one Excel file.")

# User input for the ticker
ticker_input = st.text_input("Stock Ticker (e.g., AAPL, MSFT, TSLA):", "AAPL").upper()

if st.button("Fetch Financials"):
    try:
        with st.spinner("Fetching data from Yahoo Finance..."):
            company = yf.Ticker(ticker_input)
            
            # Fetch dataframes
            income = company.financials
            balance = company.balance_sheet
            cash = company.cashflow
            
            # Check if data exists
            if income.empty or balance.empty or cash.empty:
                st.error("Could not find complete financial data for this ticker.")
            else:
                # Create an in-memory buffer for the Excel file
                buffer = io.BytesIO()
                
                with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                    income.to_excel(writer, sheet_name='Income Statement')
                    balance.to_excel(writer, sheet_name='Balance Sheet')
                    cash.to_excel(writer, sheet_name='Cash Flow')
                
                buffer.seek(0)
                
                # Download button
                st.success("Data ready!")
                st.download_button(
                    label="📥 Download Excel File",
                    data=buffer,
                    file_name=f"{ticker_input}_financials.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
    except Exception as e:
        st.error(f"An error occurred: {e}")