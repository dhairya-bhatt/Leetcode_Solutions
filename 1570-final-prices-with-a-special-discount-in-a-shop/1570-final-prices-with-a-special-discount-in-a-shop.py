class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        stack = []
        for i, a in enumerate(prices):
            while stack and prices[stack[-1]]>=a:
                prices[stack.pop()]-=a
            stack.append(i)
        return prices