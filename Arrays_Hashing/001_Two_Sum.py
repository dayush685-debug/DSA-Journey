# 001 - Two Sum
# https://leetcode.com/problems/two-sum/
#
# Given an array of integers nums and an integer target,
# return indices of the two numbers that add up to target.
#
# Time:  O(n)
# Space: O(n)

from typing import List


def twoSum(nums: List[int], target: int) -> List[int]:
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


# ── Tests ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    assert twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert twoSum([3, 2, 4], 6) == [1, 2]
    assert twoSum([3, 3], 6) == [0, 1]
    print("All tests passed.")
