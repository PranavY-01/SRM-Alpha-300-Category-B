# DSA Daily Gym | November | Week 3 | Day 30 | Problem: 344. Reverse String
# ----------------------------------------------------------------------------------------
# Write a function that reverses a string. The input string is given as an array of characters s.
# You must do this by modifying the input array in-place with O(1) extra memory.
# Constraints:
# 1 <= s.length <= 10^5
# s[i] is a printable ascii character.
# ----------------------------------------------------------------------------------------

def reverseString(s):
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]

        left += 1
        right -= 1

    return s

if __name__ == "__main__":
    # Test cases
    s = ["h","e","l","l","o"]
    print(reverseString(s))  # Output: ["o","l","l","e","h"]

    s = ["H","a","n","n","a","h"]
    print(reverseString(s))  # Output: ["h","a","n","n","a","H"]

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointers - Array
# ----------------------------------------------------------------------------------------