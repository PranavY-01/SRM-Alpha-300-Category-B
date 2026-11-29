# DSA Daily Gym | November | Week 3 | Day 29 | Practice: Weakest String Pattern 1 | 567. Permutation in String
# ----------------------------------------------------------------------------------------
# Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.
# In other words, return true if one of s1's permutations is the substring of s2.
# Constraints:
# 1 <= s1.length, s2.length <= 10^4
# s1 and s2 consist of lowercase English letters.
# ----------------------------------------------------------------------------------------

def checkInclusion(s1, s2):
    if len(s1) > len(s2):  
        return False

    s1_count = {}
    s2_count = {}

    for ch in s1:
        s1_count[ch] = s1_count.get(ch, 0) + 1

    for i in range(len(s1) - 1):
        ch = s2[i]
        s2_count[ch] = s2_count.get(ch, 0) + 1

    for i in range(len(s1) - 1, len(s2)):
        ch = s2[i]
        s2_count[ch] = s2_count.get(ch, 0) + 1

        if s2_count == s1_count:
            return True

        left_char = s2[i - len(s1) + 1]
        s2_count[left_char] -= 1

        if s2_count[left_char] == 0:
            del s2_count[left_char]

    return False

if __name__ == "__main__":
    # Test cases
    print(checkInclusion("ab", "eidbaooo"))  # Output: True
    print(checkInclusion("ab", "eidboaoo"))  # Output: False
    print(checkInclusion("adc", "dcda"))     # Output: True

# ------------------------------------------------------------------------
# Time Complexity: O(n) where n is the length of s2
# Space Complexity: O(1) since the size of the count dictionaries is bounded by the number of unique characters (26 for lowercase English letters)
# Pattern: Sliding Window 
# ------------------------------------------------------------------------