class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        start = 0
        for end in range(len(prices)):
            while start < end and prices[start] > prices[end]:
                start += 1
            profit = prices[end] - prices[start]
            max_profit = max(max_profit, profit)
        return max_profit