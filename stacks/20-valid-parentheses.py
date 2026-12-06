"""
LeetCode 20: Valid Parentheses
Difficulty: Easy
Topic: Stack

Approach:
Use a stack to keep track of opening brackets.
For each closing bracket, check whether it matches
the most recently opened bracket. Return False if
a mismatch occurs or an opening bracket remains.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def isValid(self, s: str) -> bool:
        # Initialise an empty stack (LIFO)
        stack = []

        # Iterate through each character in the string
        for char in s:

            # Push opening brackets onto the stack
            if char == "(" or char == "{" or char == "[":
                stack.append(char)

            else:
                # A closing bracket cannot match if the stack is empty
                if stack:
                    top = stack.pop()
                else:
                    return False

                # Check whether the closing bracket matches the opening bracket
                if (top == "(" and char != ")") or (top == "{" and char != "}") or (top == "[" and char != "]"):
                    return False

        # All opening brackets must have been matched
        return not stack
