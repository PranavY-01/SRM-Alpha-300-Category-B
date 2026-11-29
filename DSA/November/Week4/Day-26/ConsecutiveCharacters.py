# DSA Daily Gym | November | Week 3 | Day 26 | Problem: 1446. Consecutive Characters
# ----------------------------------------------------------------------------------------
# Given a string s, the power of the string is the maximum length of a non-empty substring that contains only one unique character.
# Return the power of the string.
# Constraints:
# 1 <= s.length <= 500
# s consists of only lowercase English letters.
# ----------------------------------------------------------------------------------------

def maxPower(s):
    if len(s) == 0:
        return 0

    current_count = 1
    max_count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            current_count += 1
        else:
            current_count = 1

        if current_count > max_count:
            max_count = current_count

    return max_count

if __name__ == "__main__":
    # Test cases
    print(maxPower("leetcode"))  # Output: 2
    print(maxPower("abbcccddddeeeeedcba"))  # Output: 5

# ------------------------------------------------------------------------
# Time Complexity: O(n) where n is the length of the string s
# Space Complexity: O(1)
# Pattern: Consecutive Characters
# ------------------------------------------------------------------------