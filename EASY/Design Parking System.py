# Date: 06-12-2026
# Problem Number: 1603
# Problem Title: Design Parking System
# LeetCode Link: https://leetcode.com/problems/design-parking-system/
# Difficulty: Easy
# Topic: Counting
# Time Complexity: O(1)
# Space Complexity: O(1)

class ParkingSystem:

    def __init__(self, big: int, medium: int, small: int):
        self.spaces = [big, medium, small]

    def addCar(self, carType: int) -> bool:
        if self.spaces[carType - 1] > 0:
            self.spaces[carType - 1] -= 1
            return True
        else:
            return False