#Imports
import requests
import json
from datetime import datetime, timedelta, timezone
import alpaca_trade_api as tradeapi
import os

# Connects to my Paper Trading account
API_KEY = os.getenv("PK5YXMPDDIUFIEBHO24RHIVG5Q")
SECRET_KEY = os.getenv("GYRcVMprX9fkP4my7FsH9PpxGH6wafg4BCFZ6sBwBmT3")

api = tradeapi.REST(
    API_KEY,
    SECRET_KEY,
    "https://paper-api.alpaca.markets",
    api_version="v2"
)

#Connects to alpaca and gets me a dictionary with stock info
def get_dict(ticker):
    url = f"https://data.alpaca.markets/v2/stocks/{ticker}/bars"

    headers = {
        "APCA-API-KEY-ID": "PK5YXMPDDIUFIEBHO24RHIVG5Q",
        "APCA-API-SECRET-KEY": "GYRcVMprX9fkP4my7FsH9PpxGH6wafg4BCFZ6sBwBmT3"
    }

    end_date = datetime.now(timezone.utc)
    start_date = end_date - timedelta(days=100)

    params = {
        "timeframe": "1Day",
        "start": start_date.isoformat(),
        "end": end_date.isoformat(),
        "limit": 1000,
        "feed": "iex"
    }

    response = requests.get(url, headers=headers, params=params)
    my_dict = response.json()
    return my_dict

#Gets the prices that I want into a clean list
def get_prices(dictionary):
    prices = []
    try:
        for result in dictionary:
            for i in dictionary[result]:
                prices.append(i["c"])
    except:
        pass

    return prices

#Saves the prices into csv files
def save_prices(prices, filepath):

    json.dump(prices, open(filepath, "w"), indent=4)

#Submits an order to my alpaca account
def submit_paper_order(ticker, side, quantity=1):

    try:
        order = api.submit_order(
            symbol=ticker,
            qty=quantity,
            side=side,
            type="market",
            time_in_force="day"
        )

        print(f"Paper order submitted: {side.upper()} {quantity} shares of {ticker}")

    except Exception as e:
        print("Order failed:", e)

#Does a simple moving average analysis of a price list
def simple_moving_average(prices):
    counter = 0
    total_profit = 0
    buy = 0
    sell = 0
    final_item = len(prices) - 1

    for price in prices:
        if counter > 5:
            #Calculate Average
            avg = (prices[counter-1] + prices[counter-2] + prices[counter-3] + prices[counter-4] + prices[counter-5])/5

            #Actual stock trading
            #Buy if the current price is cheaper than the average
            if price < avg:
                buy = price

                #Calculates profit if possible
                if sell != 0:
                    profit = price - sell
                    total_profit += profit

                #Sends out message if the last value should be bought
                if counter == final_item and price < avg:
                    print("SMA: You should buy this stock", price)
            
            #Sells if the current price is greater than the average
            elif price > avg:
                sell = price

                #Calculates profit if possible
                if buy != 0:
                    profit = price - buy
                    total_profit += profit

                #Sends out message if the last value should be sold
                if counter == final_item and price > avg:
                    print("SMA: You should sell this stock", price)
            
            #Passes if the current price is equal to the average
            else:
                pass
        counter += 1
    
    #Gets the value to return
    final_profit = round(total_profit, 2)
    return final_profit

#Does a mean reversion analysis of a price list
def mean_reversion(prices, ticker, quantity=1):
    counter = 0
    total_profit = 0
    buy = 0
    sell = 0
    final_item = len(prices) - 1

    for price in prices:
        if counter > 5:
            #Calculate Average
            avg = (prices[counter-1] + prices[counter-2] + prices[counter-3] + prices[counter-4] + prices[counter-5])/5

            #Actual stock trading
            #Buy if the current price is cheaper than the average
            if price < avg * .98:
                buy = price
                
                #Calculates the profit if possible
                if sell != 0:
                    profit = price - sell
                    total_profit += profit

                #Sends out message if the last value should be bought
                if counter == final_item and price < avg * .98:
                    print("MEAN REVERSION: You should buy this stock", price)
                    submit_paper_order(ticker, "buy", quantity)
            
            #Sells if the current price is greater than the average
            elif price > avg * 1.02:
                sell = price

                #Calculates the Profit if possible
                if buy != 0:
                    profit = price - buy
                    total_profit += profit

                #Sends out message if the last value should be sold
                if counter == final_item and price > avg * 1.02:
                    print("MEAN REVERSION: You should sell this stock", price)
                    submit_paper_order(ticker, "sell", quantity)
            
            #Passes if the current price is equal to the average
            else:
                pass
        counter += 1
    
    #Gets the value to return
    final_profit = round(total_profit, 2)
    return final_profit

#Does a gap trading analysis of a price list
def gap_trading(dictionary):
    opening_prices = []
    try:
        for result in dictionary:
            for i in dictionary[result]:
                # print(i["c"])
                opening_prices.append(i["o"])
    except:
        pass

    closing_prices = []
    try:
        for result in dictionary:
            for i in dictionary[result]:
                # print(i["c"])
                closing_prices.append(i["c"])
    except:
        pass
    
    #Find the threshold that we will be comparing the gap_percent to
    #Get average
    gap_counter = 0
    gap_total = 0

    gap_percents = []
    for i in closing_prices:
        if gap_counter > 0:
            gap_percent = (opening_prices[gap_counter] - closing_prices[gap_counter-1])/closing_prices[gap_counter-1]
            gap_percents.append(gap_percent)
            gap_total += gap_percent
        else:
            pass
        gap_counter += 1
    gap_avg = gap_total/gap_counter

    #Find the standard deviation
    std_dev_counter = 0
    squared_result = 0

    for i in gap_percents:
        squared_result += (i-gap_avg)**2
        std_dev_counter += 1
    avg_squared = squared_result/(std_dev_counter-1)
    std_dev = avg_squared**0.5

    #Calculate our threshold for the analysis
    threshold = std_dev * 1.5
    counter = 0
    total_profit = 0
    buy = 0
    sell = 0
    final_item = len(closing_prices) - 1

    #Actual gap analysis
    for price in closing_prices:
        if counter > 0:
            gap_percent = (opening_prices[counter] - closing_prices[counter-1])/closing_prices[counter-1]

            if gap_percent > threshold:
                buy = price

                #Calculates the price if possible
                if sell != 0:
                    profit = price - sell
                    total_profit += profit

                #Sends out message if the last value should be bought
                if counter == final_item and gap_percent > threshold:
                    print("GAP TRADING: You should buy this stock", price)
            
            elif gap_percent < -threshold:
                sell = price

                #Calculates profit if possilbe
                if buy != 0:
                    profit = price - buy
                    total_profit += profit

                #Sends out message if the last value should be sold
                if counter == final_item and gap_percent < -threshold:
                    print("GAP TRADING: You should sell this stock", price)

            #Passes if the current gap percent is equal to the threshold
            else:
                pass
        counter += 1

    #Gets the value to return
    final_profit = round(total_profit, 2)
    return final_profit   

#List of stocks I want to analyze
tickers = ["TSLA", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "COST", "WMT", "NFLX"]

#Dictionary to store final results
results_dict = {}

#Iterates through the list and gives me a dictionary that can be used in the analyses
for ticker in tickers:
    #File path that will be used in the save_prices function
    file_path = f"/home/ubuntu/data5510_myCode/Final Project/Stock CSVs/{ticker}.csv"

    #Dictionary that is used
    data = get_dict(ticker)

    #Gets the actual prices to be used
    prices = get_prices(data)

    #Puts data into csvs
    save_prices(prices, file_path)

    #Prints the ticker so that any print statements within the functions are organized
    print(ticker + ":")
    #Gets the final results stored into callable variables
    sma_final = simple_moving_average(prices)
    mr_final = mean_reversion(prices, ticker, 1)
    gt_final = gap_trading(data) #This strategy still uses the dictionary because it needs both opening and closing prices whereas the others just need closing
    print() #Just to split up each stock

    #Updates the dictionary
    results_dict[ticker] = {
        "simple_moving_average": sma_final,
        "mean_reversion": mr_final,
        "gap_trading": gt_final
    }

#Puts the final dictionary into a separate json file
json.dump(results_dict, open("/home/ubuntu/data5510_myCode/Final Project/results.json", "w"), indent=4)