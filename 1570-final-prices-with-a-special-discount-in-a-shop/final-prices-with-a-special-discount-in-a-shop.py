class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = prices.copy()
        stack: list[int] = []  # Indices of items still waiting for a discount

        for i, price in enumerate(prices):
            while stack and price <= prices[stack[-1]]:
                prev_idx = stack.pop()
                ans[prev_idx] -= price
            stack.append(i)

        return ans