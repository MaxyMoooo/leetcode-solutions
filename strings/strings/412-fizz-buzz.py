"""
LeetCode 412: Fizz Buzz
Difficulty: Easy
Topic: Math, String

Approach:
Iterate through numbers from 1 to n and check their
divisibility. Append "FizzBuzz" for multiples of 15,
"Fizz" for multiples of 3, "Buzz" for multiples of 5,
or the number itself as a string otherwise.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        # Initialise an empty list to store the results
        answer = []

        # Iterate through numbers from 1 to n (inclusive)
        for num in range(1, n + 1):

            # Check whether the number is divisible by both 3 and 5
            if num % 15 == 0:
                answer.append("FizzBuzz")

            # Check whether the number is divisible by 3
            elif num % 3 == 0:
                answer.append("Fizz")

            # Check whether the number is divisible by 5
            elif num % 5 == 0:
                answer.append("Buzz")

            # Convert other numbers to strings and append them
            else:
                answer.append(str(num))

        # Return the completed list of results
        return answer
