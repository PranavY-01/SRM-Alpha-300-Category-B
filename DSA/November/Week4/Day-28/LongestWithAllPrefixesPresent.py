# DSA Daily Gym | November | Week 3 | Day 28 | Problem: 1858. Longest Word With All Prefixes
# ----------------------------------------------------------------------------------------
# Given a list of strings words representing an English Dictionary, return the longest word in words such that every prefix of it is also in words.
# For example, let words = ["w","wo","wor","worl", "world"]. The word "world" has the prefixes "w", "wo", "wor", and "worl", all of which are in words.
# Return the longest word with all prefixes present in words. If there is more than one possible answer, return the longest word with the smallest lexicographical order.
# If there is no answer, return the empty string.
# Constraints:
# 1 <= words.length <= 1000
# 1 <= words[i].length <= 30
# words[i] consists of lowercase English letters.
# ----------------------------------------------------------------------------------------

def longestWord(words):
    words_set = set(words)
    longest = ""

    for word in words:
        if len(word) > len(longest) or (len(word) == len(longest) and word < longest):
            if all(word[:i] in words_set for i in range(1, len(word))):
                longest = word

    return longest

if __name__ == "__main__":
    # Test cases
    print(longestWord(["w", "wo", "wor", "worl", "world"]))  # Output: "world"
    print(longestWord(["a", "banana", "app", "appl", "ap", "apply", "apple"]))  # Output: "apple"
    print(longestWord(["a", "b", "c"]))  # Output: "a"

# ------------------------------------------------------------------------
# Time Complexity: O(n * m) where n is the number of words and m is the average length of the words
# Space Complexity: O(n) for the set of words
# Pattern: Prefix Checking - Storing words in a set for O(1) prefix lookup
# ------------------------------------------------------------------------