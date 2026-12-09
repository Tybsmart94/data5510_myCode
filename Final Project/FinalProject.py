#Imports
import requests
import json
from datetime import datetime, timedelta, timezone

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

def save_prices(dictionary, filepath):
    prices = []
    try:
        for result in dictionary:
            for i in dictionary[result]:
                prices.append(i["c"])
    except:
        pass

    #Load in the stock files
    with open(filePath, "w") as file:
        prices = file.readlines()

    #Switch values to integers and reverse the lists
    
    return prices

def simple_moving_average(dictionary):
    prices = []
    try:
        for result in dictionary:
            for i in dictionary[result]:
                prices.append(i["c"])
    except:
        pass

    counter = 0
    first_buy = True
    own_stock = False
    total_profit = 0
    first = 0
    buy = 0

    for price in prices:
        if counter > 5:
            #Calculate Average
            avg = (prices[counter-1] + prices[counter-2] + prices[counter-3] + prices[counter-4] + prices[counter-5])/5

            #Actual stock trading
            #Buy if the current price is cheaper than the average
            if price < avg and own_stock == False:
                buy = price
                own_stock = True

                #Saves the first purchase
                if first_buy == True:
                    first = price
                    first_buy = False
            
            #Sells if the current price is greater than the average
            elif price > avg and own_stock == True:
                profit = price - buy
                total_profit += profit
                own_stock = False
            
            #Passes if the current price is equal to the average
            else:
                pass
        #Just here to make the program acutally work
        counter += 1
    
    print("Simple Strat: ", total_profit)

def mean_reversion(dictionary):
    prices = []
    try:
        for result in dictionary:
            for i in dictionary[result]:
                # print(i["c"])
                prices.append(i["c"])
    except:
        pass

    counter = 0
    first_buy = True
    own_stock = False
    total_profit = 0
    first = 0
    buy = 0
    
    # print(prices)

    for price in prices:
        if counter > 5:
            #Calculate Average
            avg = (prices[counter-1] + prices[counter-2] + prices[counter-3] + prices[counter-4] + prices[counter-5])/5
            # print("AVERAGE: ", avg, "CURRENT: ", price) #For making sure that it's actually working

            #Actual stock trading
            #Buy if the current price is cheaper than the average
            if price < avg * .98 and own_stock == False: #You need to detect that you've had a buy signal and a sell before you calculate profit
                buy = price
                own_stock = True
                # print("BUY: ", buy) #For making sure that it's actually working

                #Saves the first purchase
                if first_buy == True:
                    first = price
                    first_buy = False
            
            #Sells if the current price is greater than the average
            elif price > avg * 1.02 and own_stock == True:
                profit = price - buy
                total_profit += profit
                own_stock = False
                # print("PROFIT: ", profit) #For making sure that it's actually working
            
            #Passes if the current price is equal to the average
            else:
                pass
        #Just here to make the program acutally work
        counter += 1
    
    print("Mean Reversion Strat: ", total_profit)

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
    first_buy = True
    own_stock = False
    total_profit = 0
    first = 0
    buy = 0

    #Actual gap analysis
    for price in closing_prices:
        if counter > 0:
            gap_percent = (opening_prices[counter] - closing_prices[counter-1])/closing_prices[counter-1]

            if gap_percent > threshold and own_stock == False:
                buy = price
                own_stock = True

                if first_buy == True:
                    first = price
                    first_buy = False
            
            elif gap_percent < -threshold and own_stock == True:
                profit = price - buy
                total_profit += profit
                own_stock = False

        else:
            pass
        counter += 1

    print("Gap Trading Strat: ", total_profit)       

#List of stocks I want to analyze
tickers = ["TSLA", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "COST", "WMT", "NFLX"]
# tickers = ["TSLA"]

#Iterates through the list and gives me a dictionary that can be used in the analyses
for ticker in tickers:
    file_path = f"/home/ubuntu/data5510_myCode/Final Project/Stock CSVs/{ticker}.csv"

    #Dictionary that is used
    data = get_dict(ticker)

    #Put data into csvs
    save_prices(data, file_path)

    #Gets an easy visual to see if the analyses are working
    print(ticker + ":")
    mean_reversion(data)
    simple_moving_average(data)
    gap_trading(data)
    print()
