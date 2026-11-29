# DSA Daily Gym | November | Week 3 | Day 26 | Problem: 1763. Longest Nice Substring
# ----------------------------------------------------------------------------------------
# A string s is nice if, for every letter of the alphabet that s contains, it appears both in uppercase and lowercase.
# Given a string s, return the longest substring of s that is nice. If there are multiple, return the substring of the earliest occurrence. If there are no nice substrings, return an empty string.
# Constraints:
# 1 <= s.length <= 100
# s consists of uppercase and lowercase English letters.
# ----------------------------------------------------------------------------------------

def longestNiceSubstring(s):

    def solve(start, end):
        if end - start < 2:
            return ""

        chars = set()

        for i in range(start, end):
            chars.add(s[i])

        for i in range(start, end):
            ch = s[i]
            code = ord(ch)

            if 'a' <= ch <= 'z':
                opposite = chr(code - 32)
            else:
                opposite = chr(code + 32)

            if opposite not in chars:
                left = solve(start, i)
                right = solve(i + 1, end)

                if len(left) >= len(right):
                    return left
                return right

        return s[start:end]

    return solve(0, len(s))

if __name__ == "__main__":
    # Test cases
    print(longestNiceSubstring("YazaAay"))  # Output: "aAa"
    print(longestNiceSubstring("Bb"))       # Output: "Bb"
    print(longestNiceSubstring("c"))        # Output: ""

# ------------------------------------------------------------------------
# Time Complexity: O(n^2) where n is the length of the string s
# Space Complexity: O(n) for the recursion stack
# Pattern: Divide and Conquer
# ------------------------------------------------------------------------