class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_purchase = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):
            if prices[i] < min_purchase:
                min_purchase = prices[i]
            
            profit = prices[i] - min_purchase
            max_profit = max(max_profit, profit)
            

            max_sale = prices[i]

        return max_profit