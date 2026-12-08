# Date: 08-12-2026
# Problem Number: 1710
# Problem Title: Maximum Units on a Truck
# LeetCode Link: https://leetcode.com/problems/maximum-units-on-a-truck/description/?utm_source=chatgpt.com
# Difficulty: Easy
# Topic: Array, Sort
# Time Complexity: O(N log N)
# Space Complexity: O(1)


class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)

        total = 0

        for boxes, units in boxTypes:
            take = min(boxes, truckSize)

            total += take * units
            truckSize -= take

            if truckSize == 0:
                break

        return total