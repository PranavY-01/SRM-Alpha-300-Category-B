# DSA Daily Gym | November | Week 3 | Day 27 | Problem: 451. Sort Characters By Frequency
# ----------------------------------------------------------------------------------------
# Given a string s, sort it in decreasing order based on the frequency of the characters.
# Return the sorted string. If there are multiple answers, return any of them.
# Constraints:
# 1 <= s.length <= 5 * 10^5
# s consists of uppercase and lowercase English letters and digits.
# ----------------------------------------------------------------------------------------

def frequencySort(s):
    freq = {}

    # Count character frequencies
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    items = []

    for ch in freq:
        items.append([ch, freq[ch]])

    # Insertion sort by frequency, descending
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1

        while j >= 0 and items[j][1] < current[1]:
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = current

    # Build result
    result = []

    for ch, count in items:
        for _ in range(count):
            result.append(ch)

    return "".join(result)

if __name__ == "__main__":
    # Test cases
    print(frequencySort("tree"))  # Output: "eert" or "eetr"
    print(frequencySort("cccaaa"))  # Output: "aaaccc" or "cccaaa"
    print(frequencySort("Aabb"))  # Output: "bbAa" or "bbaA"

# ------------------------------------------------------------------------
# Time Complexity: O(n^2) where n is the length of the string s 
# Space Complexity: O(n) for the frequency dictionary and result list
# Pattern: Sort Characters By Frequency
# ------------------------------------------------------------------------