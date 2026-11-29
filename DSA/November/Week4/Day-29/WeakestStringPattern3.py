# DSA Daily Gym | November | Week 3 | Day 29 | Practice: Weakest String Pattern 3 | 139. Word Break
# ----------------------------------------------------------------------------------------
# Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.
# Note that the same word in the dictionary may be reused multiple times in the segmentation.
# Constraints:
# 1 <= s.length <= 300
# 1 <= wordDict.length <= 1000
# 1 <= wordDict[i].length <= 20
# s and wordDict[i] consist of only lowercase English letters.
# All the strings of wordDict are unique.
# ----------------------------------------------------------------------------------------

def wordBreak(s, wordDict):
    word_set = set(wordDict)
    dp = [False] * (len(s) + 1)
    dp[0] = True

    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[len(s)]

if __name__ == "__main__":
    # Test cases
    print(wordBreak("leetcode", ["leet", "code"]))  # Output: True
    print(wordBreak("applepenapple", ["apple", "pen"]))  # Output: True
    print(wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]))  # Output: False

# ------------------------------------------------------------------------
# Time Complexity: O(n^2 * m) where n is the length of the string s and m is the average length of words in wordDict
# Space Complexity: O(n) for the dp array
# Pattern: Dynamic Programming (Bottom-Up) 
# ------------------------------------------------------------------------