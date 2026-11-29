# DSA Daily Gym | November | Week 3 | Day 27 | Problem: 2287. Rearrange Characters to Make Target String
# ----------------------------------------------------------------------------------------
# Given two strings s and target, return the maximum number of copies of target that can be formed by rearranging the characters of s.
# You may return 0 if it is impossible to form target from s.
# Constraints:
# 1 <= s.length, target.length <= 100
# s and target consist of lowercase English letters.
# ----------------------------------------------------------------------------------------

def rearrangeCharacters(s, target):
    available = {}
    required = {}

    # Count available characters
    for ch in s:
        available[ch] = available.get(ch, 0) + 1

    # Count required characters
    for ch in target:
        required[ch] = required.get(ch, 0) + 1

    result = len(s)

    for ch in required:
        if ch not in available:
            return 0

        possible = available[ch] // required[ch]

        if possible < result:
            result = possible

    return result


if __name__ == "__main__":
    # Test cases
    print(rearrangeCharacters("ilovecodingonleetcode", "code"))  # Output: 2
    print(rearrangeCharacters("abcba", "abc"))  # Output: 1

# ------------------------------------------------------------------------
# Time Complexity: O(n + m) where n is the length of string s and m is the length of string target
# Space Complexity: O(n + m) for the available and required dictionaries
# Pattern: Rearrange Characters to Make Target String
# ------------------------------------------------------------------------