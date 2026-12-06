"""
LeetCode 67: Add Binary
Difficulty: Medium
Topic: Strings

Approach:
Pad the shorter binary string with leading zeros.
Iterate from right to left, adding corresponding bits
and tracking the carry. Store the result in a list,
then reverse and join it to form the final string.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        output = []
        carry = 0

        # Pad the shorter string so both strings have equal length
        if len(a) > len(b):
            b = b.zfill(len(a))
        else:
            a = a.zfill(len(b))

        # Iterate backwards, starting from the least significant bit
        for i in range(len(a) - 1, -1, -1):
            if carry == 0:
                if a[i] == "1" and b[i] == "1":
                    output.append("0")
                    carry = 1
                elif a[i] == "0" and b[i] == "0":
                    output.append("0")
                else:
                    output.append("1")
            else:
                if a[i] == "1" and b[i] == "1":
                    output.append("1")
                elif a[i] == "0" and b[i] == "0":
                    output.append("1")
                    carry = 0
                else:
                    output.append("0")

        # Append any remaining carry
        if carry == 1:
            output.append("1")

        # Reverse the output and join the bits into a string
        return "".join(reversed(output))
