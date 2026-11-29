# DSA Daily Gym | November | Week 3 | Day 25 | Problem: 415. Add Strings
# ----------------------------------------------------------------------------------------
# Given two non-negative integers num1 and num2 represented as string, return the sum of num1 and num2 as a string.
# You must solve the problem without using any built-in library for handling large integers (such as BigInteger). You must also not convert the inputs to integers directly.
# Constraints:
# 1 <= num1.length, num2.length <= 10^4
# num1 and num2 consist of only digits.
# Both num1 and num2 do not contain any leading zeros except for the zero itself.
# ----------------------------------------------------------------------------------------

def addStrings(num1, num2):
    result = []
    carry = 0
    i, j = len(num1) - 1, len(num2) - 1

    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += int(num1[i])
            i -= 1
        if j >= 0:
            total += int(num2[j])
            j -= 1

        carry = total // 10
        result.append(str(total % 10))

    return ''.join(reversed(result))

if __name__ == "__main__":
    # Test cases
    print(addStrings("11", "123"))        # Output: "134"
    print(addStrings("456", "77"))        # Output: "533"
    print(addStrings("0", "0"))           # Output: "0"

# ------------------------------------------------------------------------
# Time Complexity: O(max(m, n)) where m and n are the lengths of num1 and num2
# Space Complexity: O(max(m, n))
# Pattern: String Addition
# ------------------------------------------------------------------------
