# 003 - Valid Anagram
# https://leetcode.com/problems/valid-anagram/
#
# Given two strings s and t, return True if t is an anagram of s.
# An anagram uses all the original letters exactly once.
#
# Time:  O(n)
# Space: O(1)  — at most 26 keys in the counter

from collections import Counter


def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


# ── Tests ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    assert isAnagram("anagram", "nagaram") == True
    assert isAnagram("rat", "car") == False
    assert isAnagram("a", "a") == True
    assert isAnagram("ab", "a") == False
    print("All tests passed.")
