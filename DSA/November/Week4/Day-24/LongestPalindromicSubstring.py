# DSA Daily Gym | November | Week 3 | Day 24 | Problem: 5. Longest Palindromic Substring
# ----------------------------------------------------------------------------------------
# Given a string s, return the longest palindromic substring in s.
# A string is called a palindrome string if the reverse of that string is the same as the original string.
# Constraints:
# 1 <= s.length <= 1000
# s consist of only digits and English letters.
# ----------------------------------------------------------------------------------------

def expandAroundCenter(s, left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return right - left - 1

def longestPalindrome(s):
    if len(s) < 1:
        return ""

    start, end = 0, 0

    for i in range(len(s)):
        len1 = expandAroundCenter(s, i, i)      # Odd length palindrome
        len2 = expandAroundCenter(s, i, i + 1)  # Even length palindrome
        max_len = max(len1, len2)

        if max_len > (end - start):
            start = i - (max_len - 1) // 2
            end = i + max_len // 2

    return s[start:end + 1]

if __name__ == "__main__":
    # Test cases
    print(longestPalindrome("babad"))  # Output: "bab" or "aba"
    print(longestPalindrome("cbbd"))   # Output: "bb"

# ------------------------------------------------------------------------
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# Pattern: Expand Around Center
# ------------------------------------------------------------------------
