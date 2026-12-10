"""
LeetCode 1: Two Sum
Difficulty: Easy
Topic: Array, Hash Table

Approach:
Use a dictionary to store previously encountered numbers
and their indices. For each number, calculate its
complement (target - num) and check whether it already
exists in the dictionary. Return both indices if found.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Initialise an empty dictionary to store numbers and their indices
        seen_nums = {}

        # Iterate through each number in the list with its index
        for index, num in enumerate(nums):

            # Calculate the number needed to reach the target
            complement = target - num

            # Check whether the complement has already been encountered
            if complement in seen_nums:
                return [seen_nums[complement], index]

            # Store the current number and its index
            seen_nums[num] = index

        # Return an empty list if no valid pair is found
        return []
