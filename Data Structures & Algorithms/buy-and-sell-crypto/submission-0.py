class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP,minB = 0 , prices[0]

        for price in prices:
            maxP = max(maxP, price - minB)
            minB = min(minB, price)

        return maxP