# 002 - Contains Duplicate
# https://leetcode.com/problems/contains-duplicate/
#
# Given an integer array nums, return True if any value appears
# at least twice, and False if every element is distinct.
#
# Time:  O(n)
# Space: O(n)

from typing import List


def containsDuplicate(nums: List[int]) -> bool:
    return len(nums) != len(set(nums))


# ── Tests ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    assert containsDuplicate([1, 2, 3, 1]) == True
    assert containsDuplicate([1, 2, 3, 4]) == False
    assert containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) == True
    print("All tests passed.")
