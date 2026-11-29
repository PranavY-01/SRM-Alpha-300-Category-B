# DSA Daily Gym | November | Week 3 | Day 23 | Problem: 1657. Determine if Two Strings Are Close
# ----------------------------------------------------------------------------------------
# Two strings are considered close if you can attain one from the other using the following operations:
# Operation 1: Swap any two existing characters.
# For example, abcde -> aecdb
# Operation 2: Transform every occurrence of one existing character into another existing character, and do the same with the other character.
# For example, aacabb -> bbcbaa (all a's turn into b's, and all b's turn into a's)
# You can use the operations on either string as many times as necessary.
# Given two strings, word1 and word2, return true if word1 and word2 are close, and false otherwise.
# Constraints:
# 1 <= word1.length, word2.length <= 10^5
# word1 and word2 contain only lowercase English letters.
# ----------------------------------------------------------------------------------------

def closeStrings(word1, word2):
    if len(word1) != len(word2):
        return False

    freq1 = {}
    freq2 = {}

    for ch in word1:
        freq1[ch] = freq1.get(ch, 0) + 1

    for ch in word2:
        freq2[ch] = freq2.get(ch, 0) + 1

    # Both strings must contain the same distinct characters
    if len(freq1) != len(freq2):
        return False

    for ch in freq1:
        if ch not in freq2:
            return False

    # Count how often each frequency occurs
    count1 = {}
    count2 = {}

    for ch in freq1:
        f = freq1[ch]
        count1[f] = count1.get(f, 0) + 1

    for ch in freq2:
        f = freq2[ch]
        count2[f] = count2.get(f, 0) + 1

    if len(count1) != len(count2):
        return False

    for f in count1:
        if count1[f] != count2.get(f, 0):
            return False

    return True

if __name__ == "__main__":
    # Test cases
    print(closeStrings("abc", "bca"))  # True
    print(closeStrings("a", "aa"))     # False
    print(closeStrings("cabbba", "abbccc"))  # True
    print(closeStrings("cabbba", "aabbss"))  # False

# ------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(n)
# Pattern: Hashing - Frequency Counting
# ------------------------------------------------------------------------