class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest = prices[0]
        best = 0

        for price in prices:
            cheapest = min(cheapest, price)
            profit = price - cheapest        # if I sell today
            best = max(best, profit)

        return best