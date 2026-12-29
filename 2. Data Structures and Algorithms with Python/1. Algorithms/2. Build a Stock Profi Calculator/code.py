def max_profit(stockprices):
    profit = 0
    stockprice_lowest = None
    highest_profit = None

    if len(stockprices) <= 1:
        return 0

    for index, stockprice in enumerate(stockprices):
        if index == 0:
            stockprice_lowest = stockprice
            continue

        if stockprice_lowest == None or stockprice < stockprice_lowest:
            stockprice_lowest = stockprice

        profit = stockprice - stockprice_lowest
        print(profit)
        if highest_profit == None or profit > highest_profit:
            highest_profit = profit

    return highest_profit
 

print(max_profit([4])) 