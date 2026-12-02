"""
You are given an array of integers arr. Consider its elements in pairs: (arr[0], arr[1]), (arr[2], arr[3]), and so on.

Arrange the elements of each pair in ascending order: swap the two elements if the left one is greater than the right one.

If arr has an odd number of elements, the last element stays where it is.

Example

For arr = [1, 5, 7, 3, 2, 1], the output should be solution(arr) = [1, 5, 3, 7, 1, 2].

(1, 5) already sorted
(7, 3) becomes (3, 7)
(2, 1) becomes (1, 2)
Constraints

1 ≤ arr.length ≤ 1000
-10⁹ ≤ arr[i] ≤ 10⁹
"""


def solution(arr):
    i = 0
    if len(arr) % 2 == 0:
        length = len(arr)
    else:
        length = len(arr) - 1
        
    for i in range(0, length, 2):
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
        
        
    return arr

# Time complexity: O(n)
# Space complexity: O(1)

#Approah: initialize index variable to 0, loop through array and compare, if value at current index is greater than value at current index + 1, swap. increase current index by 2. but first check if array lenghth is even or odd
