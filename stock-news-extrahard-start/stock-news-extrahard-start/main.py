STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
import os
import requests
import sys
import os
from twilio.rest import Client
sys.stdout.reconfigure(encoding="utf-8") #fixed error :UnicodeEncodeError: 'charmap' codec can't encode characters in position 9410-9413: character maps to <undefined> on step 2
## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

api_key = os.environ.get("OWM_API_KEY")
account_sid = os.environ.get("ACCOUNT_SID")
auth_token =  os.environ.get("AUTH_TOKEN")

Stock_api = os.environ.get("STOCK_API")
News_api = "d8ed8a9eb52942618c70a039e601b818"
stock_params ={
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK ,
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
print(yesterday_price)
print(dayBefore_price)
difference = yesterday_price - dayBefore_price
if difference > 0:
    arrow = "🔺"
else:
    arrow = "🔻"

percentage_change = abs(((yesterday_price - dayBefore_price) /dayBefore_price ) * 100)
print(percentage_change)
if percentage_change > 1:
## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 
    NewsEndPoint = "https://newsapi.org/v2/everything"
    News_params ={
        "apiKey" :News_api,
        "q": COMPANY_NAME,
        "from": dates[0],
        "to":dates[2],
        "sortBy": "publishedAt",

    }

    News_get_data = requests.get(NewsEndPoint, params=News_params)
    News_get_data.raise_for_status()
    News_data = News_get_data.json()
    New_list = News_data["articles"][:3] #gets the the first 3



## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 
    for i in range(len(New_list)):
        client = Client(account_sid, auth_token)
        message = client.messages \
            .create(
                body=f"{STOCK}: {arrow}{round(percentage_change)}%\nHeadline:{New_list[i]['title']} \nBrief:{New_list[i]['description']}",
                from_="whatsapp:+14155238886",
                to ="whatsapp:+639194021254"
            )
        
        print(message.status)
            
        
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

