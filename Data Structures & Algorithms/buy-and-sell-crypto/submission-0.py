class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0  # buy day
        maxProfit = 0

        for right in range(1, len(prices)):  # sell day
            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]
                maxProfit = max(maxProfit, profit)
            else:
                left = right  # found a cheaper price to buy

        return maxProfit