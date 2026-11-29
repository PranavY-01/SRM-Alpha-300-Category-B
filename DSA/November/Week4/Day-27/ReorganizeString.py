# DSA Daily Gym | November | Week 3 | Day 27 | Problem: 767. Reorganize String
# ----------------------------------------------------------------------------------------
# Given a string s, rearrange the characters of s so that any two adjacent characters are not the same.
# Return any possible rearrangement of s or return an empty string if not possible.
# Constraints:
# 1 <= s.length <= 500
# s consists of lowercase English letters.
# ----------------------------------------------------------------------------------------

def reorganizeString(s):
    n = len(s)

    if n <= 1:
        return s

    freq = {}

    # Count frequencies
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    items = []
    max_count = 0

    for ch in freq:
        count = freq[ch]
        items.append([ch, count])

        if count > max_count:
            max_count = count

    # Check feasibility
    if max_count > (n + 1) // 2:
        return ""

    # Insertion sort by frequency, descending
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1

        while j >= 0 and items[j][1] < current[1]:
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = current

    # Place characters at even indices, then odd indices
    result = [""] * n
    index = 0

    for ch, count in items:
        for _ in range(count):
            if index >= n:
                index = 1

            result[index] = ch
            index += 2

    return "".join(result)

if __name__ == "__main__":
    # Test cases
    print(reorganizeString("aab"))  # Output: "aba"
    print(reorganizeString("aaab"))  # Output: ""

# ------------------------------------------------------------------------
# Time Complexity: O(n^2) where n is the length of the string s
# Space Complexity: O(n) for the frequency dictionary and result list
# Pattern: Reorganize String
# ------------------------------------------------------------------------