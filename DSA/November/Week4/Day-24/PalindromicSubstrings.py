# DSA Daily Gym | November | Week 3 | Day 24 | Problem: 647. Palindromic Substrings
# ----------------------------------------------------------------------------------------
# Given a string s, return the number of palindromic substrings in it.
# A string is called a palindrome string if the reverse of that string is the same as the original string.
# A substring is a contiguous sequence of characters within the string.
# Constraints:
# 1 <= s.length <= 1000
# s consist of only digits and English letters.
# ----------------------------------------------------------------------------------------

def countSubstrings(s):
    n = len(s)
    count = 0

    def expand(left, right):
        nonlocal count

        while (left >= 0 and right < n
               and s[left] == s[right]):

            count += 1

            left -= 1
            right += 1

    for i in range(n):

        # Odd-length centers
        expand(i, i)

        # Even-length centers
        expand(i, i + 1)

    return count

if __name__ == "__main__":
    # Test cases
    print(countSubstrings("abc"))  # Output: 3
    print(countSubstrings("aaa"))  # Output: 6

# ------------------------------------------------------------------------
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# Pattern: Center Expansion
# ------------------------------------------------------------------------