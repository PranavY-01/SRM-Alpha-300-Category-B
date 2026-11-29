# DSA Daily Gym | November | Week 3 | Day 25 | Problem: 67. Add Binary
# ----------------------------------------------------------------------------------------
# Given two binary strings a and b, return their sum as a binary string.
# Constraints:
# 1 <= a.length, b.length <= 10^4
# a and b consist only of '0' or '1' characters.
# Each string does not contain leading zeros except for the zero itself.
# ----------------------------------------------------------------------------------------

def addBinary(a, b):
    result = []
    carry = 0
    i, j = len(a) - 1, len(b) - 1

    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += int(a[i])
            i -= 1
        if j >= 0:
            total += int(b[j])
            j -= 1

        carry = total // 2
        result.append(str(total % 2))

    return ''.join(reversed(result))

if __name__ == "__main__":
    # Test cases
    print(addBinary("11", "1"))        # Output: "100"
    print(addBinary("1010", "1011"))   # Output: "10101"

# ------------------------------------------------------------------------
# Time Complexity: O(max(m, n)) where m and n are the lengths of a and b
# Space Complexity: O(max(m, n))
# Pattern: Binary Addition
# ------------------------------------------------------------------------