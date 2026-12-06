import requests
from twilio.rest import Client


STOCK_API_KEY = "6U1MJYU5JBMNX0U9"
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
TWILIO_SID = "AC13fb081cb158e67ac7dc945d77c9417c"
TWILIO_AUTH_TOKEN = "1d10e9430bea8dc7f54c41289640ff97"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY,
}
response = requests.get(STOCK_ENDPOINT, params=stock_params)
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]
yesterday = data_list[0]
yesterdays_closing_price = yesterday["4. close"]


day_before_yesterday_data = data_list[1]
day_before_yesterday_closing_price = day_before_yesterday_data["4. close"]

difference = abs(float(yesterdays_closing_price) - float(day_before_yesterday_closing_price))

diff_percent = (difference / float(yesterdays_closing_price)) * 100


if diff_percent > 1:
    news_params = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME,
    }
news_response = requests.get(NEWS_ENDPOINT, params=news_params)
articles = news_response.json()["articles"]

three_articles = articles[:3]

formatted_articles = [f"Headline: {article['title']}. \nBrief: {article ['description']}" for article in three_articles]

client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
message = client.messages.create(
    body=article,
    from_="+17372583478",
    to="+14438247523"
)






