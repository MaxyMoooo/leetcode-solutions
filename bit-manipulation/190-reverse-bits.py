"""
LeetCode 190: Reverse Bits

Difficulty: Easy
Topic: Bit Manipulation

Approach:
Convert the integer to a binary string, pad it to 32 bits,
reverse the string, and convert it back to a decimal integer.

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def reverseBits(self, n: int) -> int:
        # Convert the integer to binary, removing the '0b' prefix
        binary_num = bin(n)[2:]

        # Pad with leading zeros to make it exactly 32 bits
        binary_num = binary_num.zfill(32)

        # Reverse the order of the bits
        binary_num = "".join(reversed(binary_num))

        # Convert the reversed binary string back to decimal
        decimal_num = int(binary_num, 2)

        return decimal_num
