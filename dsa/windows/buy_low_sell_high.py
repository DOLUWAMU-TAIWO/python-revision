def best_time_to_buy_and_sell_stock(prices):
    left = 0  ##buy
    right = 1 ##sell
    max_profit = 0

    while right < len(prices):
        if prices[left] < prices[right]:
            profit = prices[right] - prices[left]
            max_profit = max(max_profit, profit)
        else:
            left = right    #shift to the minimum
        right += 1
    return max_profit