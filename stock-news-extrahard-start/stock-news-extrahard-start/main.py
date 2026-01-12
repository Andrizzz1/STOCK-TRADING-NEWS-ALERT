STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
import os
import requests
## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
Stock_api = os.environ.get("STOCK_API")
stock_params ={
    "function":"TIME_SERIES_DAILY",
    "symbol":"IBM",
    "outputsize":"Compact",
    "apikey":Stock_api
}
Stock_data = requests.get("https://www.alphavantage.co/query", params=stock_params)
Stock_data.raise_for_status()
Get_stock_data = Stock_data.json()

time_series = Get_stock_data["Time Series (Daily)"]
dates = list(time_series)

yesterday_price = float(time_series[dates[0]]["4. close"])
dayBefore_price = float(time_series[dates[1]]["4. close"])

percentage_change = ((yesterday_price - dayBefore_price) /dayBefore_price ) * 100
if percentage_change > 5:
    print("Get News")

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 


#Optional: Format the SMS message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

