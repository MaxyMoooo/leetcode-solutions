"""
LeetCode 2295 - Replace Elements in an Array

Uses a dictionary to map each number to its index,
allowing efficient replacements without searching the list.

Time Complexity: O(n + m)
Space Complexity: O(n)
"""

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_dict = {}

        # Store each number's index in the dictionary
        for index, num in enumerate(nums):
            num_dict[num] = index

        # Process each replacement operation
        for old_num, new_num in operations:
            # Find the index of the number being replaced
            index = num_dict[old_num]

            # Replace the number at that index
            nums[index] = new_num

            # Update the dictionary to reflect the replacement
            del num_dict[old_num]
            num_dict[new_num] = index

        return nums
