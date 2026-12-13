# Date: 13-12-2026
# Problem Number: 2231
# Problem Title: Largest Number After Digit Swaps by Parity
# LeetCode Linkhttps://leetcode.com/problems/largest-number-after-digit-swaps-by-parity/
# Difficulty: Easy
# Topic: Sorting
# Time Complexity: O(N log N)
# Space Complexity: O(N)
class Solution:
    def largestInteger(self, num: int) -> int:
        digits = list(str(num))

        even = []
        odd = []

        for digit in digits:
            if int(digit) % 2 == 0:
                even.append(digit)
            else:
                odd.append(digit)

        even.sort(reverse=True)
        odd.sort(reverse=True)

        e = 0
        o = 0
        result = ""

        for digit in digits:
            if int(digit) % 2 == 0:
                result += even[e]
                e += 1
            else:
                result += odd[o]
                o += 1

        return int(result)