"""
LeetCode 121: Best Time to Buy and Sell Stock
Difficulty: Easy
Topic: Arrays

Approach:
Track the minimum stock price seen so far and calculate
the potential profit at each price. Update the maximum
profit whenever a better opportunity is found.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        potential_profit = 0
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            potential_profit = price - min_price

            if potential_profit > max_profit:
                max_profit = potential_profit

        return max_profit
