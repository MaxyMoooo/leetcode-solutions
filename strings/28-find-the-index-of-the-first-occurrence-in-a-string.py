
"""
LeetCode 28: Find the Index of the First Occurrence in a String
Difficulty: Easy
Topic: Strings

Approach:
Check whether needle exists in haystack using the in operator.
If found, use index() to return its first occurrence.
Otherwise, return -1.

Time Complexity: O(n * m) worst case
Space Complexity: O(1) auxiliary
"""

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Check whether needle exists in haystack
        contains = needle in haystack

        # If needle is found, return its first occurrence
        if contains:
            first_occurrence = haystack.index(needle)
            return first_occurrence

        # Return -1 if needle is not found
        return -1
