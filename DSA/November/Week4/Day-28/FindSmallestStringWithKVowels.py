# DSA Daily Gym | November | Week 3 | Day 28 | Problem: Find Smallest String with K Vowels
# ----------------------------------------------------------------------------------------
# Given an integer k, return the lexicographically smallest string with length equal to k that contains only vowels (a, e, i, o, u) and is in non-decreasing order.
# Constraints:
# 1 <= k <= 1000
# ----------------------------------------------------------------------------------------

def smallestString(n, k):
    if k < 0 or k > n:
        return ""

    result = []

    # Place k vowels
    for i in range(k):
        result.append('a')

    # Place remaining consonants
    for i in range(n - k):
        result.append('b')

    return "".join(result)

if __name__ == "__main__":
    # Test cases
    print(smallestString(5, 3))  # Output: "aaabb"
    print(smallestString(7, 4))  # Output: "aaaabbb"
    print(smallestString(10, 5))  # Output: "aaaaabbbbb"

# ------------------------------------------------------------------------
# Time Complexity: O(n) where n is the length of the string
# Space Complexity: O(n) for storing the result string
# Pattern: Constructing string 
# ------------------------------------------------------------------------
