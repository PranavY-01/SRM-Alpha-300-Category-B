# DSA Daily Gym | November | Week 3 | Day 23 | Problem: 1790. Check if One String Swap Can Make Strings Equal
# ----------------------------------------------------------------------------------------
# You are given two strings s1 and s2 of equal length. A string swap is an operation where you choose two indices in a string (not necessarily different) and swap the characters at these indices.
# Return true if it is possible to make both strings equal by performing at most one string swap on exactly one of the strings. Otherwise, return false.
# Constraints:
# 1 <= s1.length, s2.length <= 100
# s1 and s2 consist of only lowercase English letters.
# ----------------------------------------------------------------------------------------

def areAlmostEqual(s1, s2):
    if len(s1) != len(s2):
        return False

    mismatch = []

    for i in range(len(s1)):
        if s1[i] != s2[i]:
            mismatch.append(i)

            if len(mismatch) > 2:
                return False

    if len(mismatch) == 0:
        return True

    if len(mismatch) != 2:
        return False

    i = mismatch[0]
    j = mismatch[1]

    return s1[i] == s2[j] and s1[j] == s2[i]

if __name__ == "__main__":
    # Test cases
    print(areAlmostEqual("bank", "kanb"))  # True
    print(areAlmostEqual("attack", "defend"))  # False
    print(areAlmostEqual("kelb", "kelb"))  # True
    print(areAlmostEqual("abcd", "dcba"))  # False

# ------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointers / Mismatch Tracking
# ------------------------------------------------------------------------
