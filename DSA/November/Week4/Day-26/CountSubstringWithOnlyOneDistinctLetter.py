# DSA Daily Gym | November | Week 3 | Day 26 | Problem: 1180. Count Substrings with Only One Distinct Letter
# ----------------------------------------------------------------------------------------
# Given a string s, return the number of substrings that have only one distinct letter.
# A substring is a contiguous sequence of characters within a string.
# Constraints:
# 1 <= s.length <= 100
# s consists of only lowercase English letters.
# ----------------------------------------------------------------------------------------

def countSubstrings(s):
    if len(s) == 0:
        return 0

    total = 0
    run_length = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            run_length += 1
        else:
            total += (run_length * (run_length + 1)) // 2
            run_length = 1

    # Process the final run
    total += (run_length * (run_length + 1)) // 2

    return total

if __name__ == "__main__":
    # Test cases
    print(countSubstrings("aaaba"))  # Output: 8
    print(countSubstrings("aaaaaaaaaa"))  # Output: 55
    print(countSubstrings("abc"))  # Output: 3

# ------------------------------------------------------------------------
# Time Complexity: O(n) where n is the length of the string s
# Space Complexity: O(1)
# Pattern: Counting Substrings with One Distinct Letter
# ------------------------------------------------------------------------