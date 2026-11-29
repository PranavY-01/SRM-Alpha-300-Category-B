# DSA Daily Gym | November | Week 3 | Day 24 | Problem: 214. Shortest Palindrome
# ----------------------------------------------------------------------------------------
# Given a string s, you are allowed to convert it to a palindrome by adding characters in front of it. Find and return the shortest palindrome you can find by performing this transformation.
# Constraints:
# 0 <= s.length <= 5 * 10^4
# s consists of lowercase English letters only.
# ----------------------------------------------------------------------------------------

def shortestPalindrome(s):
    if not s:
        return s

    rev_s = s[::-1]
    combined = s + "#" + rev_s
    lps = [0] * len(combined)

    for i in range(1, len(combined)):
        length = lps[i - 1]

        while length > 0 and combined[i] != combined[length]:
            length = lps[length - 1]

        if combined[i] == combined[length]:
            length += 1

        lps[i] = length

    to_add = rev_s[:len(s) - lps[-1]]
    return to_add + s

if __name__ == "__main__":
    # Test cases
    print(shortestPalindrome("aacecaaa"))  # Output: "aaacecaaa"
    print(shortestPalindrome("abcd"))      # Output: "dcbabcd"

# ------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(n)
# Pattern: Longest Prefix Suffix
# ------------------------------------------------------------------------