"""Given an array of positive integers, return how many of its elements have an even number of digits.

Example

For numbers = [12, 134, 111, 1111, 10], the output should be solution(numbers) = 3.

12 has 2 digits: even ✓
134 has 3 digits: odd
111 has 3 digits: odd
1111 has 4 digits: even ✓
10 has 2 digits: even ✓
Constraints

1 ≤ numbers.length ≤ 1000
1 ≤ numbers[i] ≤ 10⁹
"""


def solution(numbers):
    even = 0
    for number in numbers:
        number = str(number)
        if len(number) % 2 == 0:
            even += 1
    return even


# Time complexity: O(n . d), n is the length of the array. we loop through the array once, converting each element to a string and checking its length, which takes O(d) time, where d is the number of digits in the number. In the worst case, d can be at most 10 (for numbers up to 10^9), so we can consider it as a constant factor. Therefore, the overall time complexity is O(n).
# Space complexity: O(1), we use a constant amount of space for the counter variable, even.

# Approah:
# Set a counter variable to 0
# Loop through the array and convert each element to a string
# Check the length of the string eof each element and if it is divisible by 2 without a remainder, increase the counter variable by 1
# Return the counter variable at the end of the loop


# Another approach is to use the built-in filter function to filter out the elements with an even number of digits and then return the length of the filtered list.


def another_approach(numbers):
    return len(list(filter(lambda x: len(str(x)) % 2 == 0, numbers)))
