# DSA Daily Gym | November | Week 3 | Day 23 | Problem: 1758. Minimum Changes To Make Alternating Binary String
# ----------------------------------------------------------------------------------------
# Given a string s consisting only of the characters '0' and '1', return the minimum number of character flips required to make s alternate.
# The string is called alternating if no two adjacent characters are equal. For example, the string "010" is alternating, while the string "0100" is not.
# Constraints:
# 1 <= s.length <= 10^4
# s[i] is either '0' or '1'.
# ----------------------------------------------------------------------------------------

def minOperations(s):
    changes0 = 0
    changes1 = 0

    for i in range(len(s)):
        expected0 = "0" if i % 2 == 0 else "1"
        expected1 = "1" if i % 2 == 0 else "0"

        if s[i] != expected0:
            changes0 += 1

        if s[i] != expected1:
            changes1 += 1

    return min(changes0, changes1)

if __name__ == "__main__":
    # Test cases
    print(minOperations("0100"))  # Output: 1
    print(minOperations("10"))    # Output: 0
    print(minOperations("1111"))  # Output: 2

# ------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Counting and Comparison
# ------------------------------------------------------------------------