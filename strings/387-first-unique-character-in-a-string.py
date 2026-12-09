"""
LeetCode 387: First Unique Character in a String
Difficulty: Easy
Topic: Hash Table, String

Approach:
Use a dictionary to count the frequency of each character.
Iterate through the string again using enumerate() to find
the first character with a frequency of one. Return its index
or -1 if no unique character exists.

Time Complexity: O(n)
Space Complexity: O(k)
"""

class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Initialise an empty dictionary to store character frequencies
        char_dict = {}

        # Iterate through each character in the string
        for letter in s:

            # Increment the character count if it already exists
            if letter in char_dict:
                char_dict[letter] += 1
            else:
                # Initialise the character count to one
                char_dict[letter] = 1

        # Iterate through the string with its corresponding indices
        for index, letter in enumerate(s):

            # Return the index of the first character appearing once
            if char_dict[letter] == 1:
                return index

        # Return -1 if no unique character exists
        return -1
