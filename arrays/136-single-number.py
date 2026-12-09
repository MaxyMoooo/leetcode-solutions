"""
LeetCode 136: Single Number
Difficulty: Easy
Topic: Array / Hash Table

Approach:
Use a dictionary to count how many times each
number appears in the list. Iterate through the
dictionary to find and return the number that
appears exactly once.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        # Initialise an empty dictionary to store number frequencies
        num_dict = {}
        
        # Count how many times each number appears
        for num in nums:
            if num in num_dict:
                num_dict[num] += 1
            else:
                num_dict[num] = 1
        
        # Find the number that only appears once
        for key, value in num_dict.items():
            if value == 1:
                return key
