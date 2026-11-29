# DSA Daily Gym | November | Week 3 | Day 28 | Problem: 1455. Check If a Word Occurs As a Prefix of Any Word in a Sentence
# ----------------------------------------------------------------------------------------
# Given a sentence that consists of some words separated by a single space, and a searchWord, check if searchWord is a prefix of any word in sentence.
# Return the index of the word in sentence (0-indexed) where searchWord is a prefix of this word. If searchWord is a prefix of more than one word, return the index of the first word (minimum index). If there is no such word return -1.
# A prefix of a string s is any leading contiguous substring of s.
# Constraints:
# 1 <= sentence.length <= 100
# sentence consists of lowercase English letters and spaces.
# There is at least one word in sentence.
# 1 <= searchWord.length <= 10
# searchWord consists of lowercase English letters.
# ----------------------------------------------------------------------------------------

def isPrefix(word, searchWord):
    if len(searchWord) > len(word):
        return False

    for i in range(len(searchWord)):
        if word[i] != searchWord[i]:
            return False

    return True

def isPrefixOfWord(sentence, searchWord):
    words = sentence.split()

    for i in range(len(words)):
        if isPrefix(words[i], searchWord):
            return i + 1

    return -1

if __name__ == "__main__":
    # Test cases
    print(isPrefixOfWord("i love eating burger", "burg"))  # Output: 3
    print(isPrefixOfWord("this problem is an easy problem", "pro"))  # Output: 1
    print(isPrefixOfWord("i am tired", "you"))  # Output: -1

# ------------------------------------------------------------------------
# Time Complexity: O(n * m) where n is the number of words in the sentence and m is the length of searchWord
# Space Complexity: O(n) for storing the words in a list
# Pattern: Prefix Check - Split then check
# ------------------------------------------------------------------------