# DSA Daily Gym | November | Week 3 | Day 25 | Problem: 405. Convert a Number to Hexadecimal
# ----------------------------------------------------------------------------------------
# Given an integer num, return a string representing its hexadecimal representation. For negative integers, two’s complement method is used.
# All the letters in the hexadecimal representation should be lowercase. The hexadecimal string should not contain extra leading zeros. If the number is zero, it is represented by a single zero character '0'; otherwise, the first character in the hexadecimal string will not be the zero character.
# Constraints:
# -2^31 <= num <= 2^31 - 1
# ----------------------------------------------------------------------------------------

def toHex(num):
    if num == 0:
        return "0"

    if num < 0:
        num += 2 ** 32

    hex_chars = "0123456789abcdef"
    result = ""

    while num > 0:
        result = hex_chars[num % 16] + result
        num //= 16

    return result

if __name__ == "__main__":
    # Test cases
    print(toHex(26))        # Output: "1a"
    print(toHex(-1))        # Output: "ffffffff"

# ------------------------------------------------------------------------
# Time Complexity: O(log n)
# Space Complexity: O(1)
# Pattern: Number Conversion
# ------------------------------------------------------------------------