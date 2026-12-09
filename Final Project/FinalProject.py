#Imports
import requests
import json

def mean_reversion_strategy(dictionary):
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
            if price < avg * .98 and own_stock == False:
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

def simple_moving_average(dictionary):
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

    for price in prices:
        if counter > 5:
            #Calculate Average
            avg = (prices[counter-1] + prices[counter-2] + prices[counter-3] + prices[counter-4] + prices[counter-5])/5
            # print("AVERAGE: ", avg, "CURRENT: ", price) #For making sure that it's actually working

            #Actual stock trading
            #Buy if the current price is cheaper than the average
            if price < avg and own_stock == False:
                buy = price
                own_stock = True
                # print("BUY: ", buy) #For making sure that it's actually working

                #Saves the first purchase
                if first_buy == True:
                    first = price
                    first_buy = False
            
            #Sells if the current price is greater than the average
            elif price > avg and own_stock == True:
                profit = price - buy
                total_profit += profit
                own_stock = False
                # print("PROFIT: ", profit) #For making sure that it's actually working
            
            #Passes if the current price is equal to the average
            else:
                pass
        #Just here to make the program acutally work
        counter += 1
    
    print("Simple Strat: ", total_profit)

    
            
tickers = ["TSLA", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "COST", "WMT", "NFLX"]

for ticker in tickers:
    url = f"https://data.alpaca.markets/v2/stocks/{ticker}/bars"

    headers = {
        "APCA-API-KEY-ID": "PK5YXMPDDIUFIEBHO24RHIVG5Q",
        "APCA-API-SECRET-KEY": "GYRcVMprX9fkP4my7FsH9PpxGH6wafg4BCFZ6sBwBmT3"
    }

    params = {
        "timeframe": "1Day",
        "start": "2026-09-01",
        "end": "2026-12-09",
        "limit": 1000,
        "feed": "iex"
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    print(ticker + ":")
    mean_reversion_strategy(data)
    simple_moving_average(data)
    print()
