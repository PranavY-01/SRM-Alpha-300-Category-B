# DSA Daily Gym | November | Week 3 | Day 29 | Practice: Weakest String Pattern 2 | 131. Palindrome Partitioning
# ----------------------------------------------------------------------------------------
# Given a string s, partition s such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of s.
# Constraints:
# 1 <= s.length <= 16
# s contains only lowercase English letters.
# ----------------------------------------------------------------------------------------

def partition(s):
    result = []
    current_partition = []

    def is_palindrome(substring):
        return substring == substring[::-1]

    def backtrack(start):
        if start == len(s):
            result.append(current_partition[:])
            return

        for end in range(start + 1, len(s) + 1):
            substring = s[start:end]
            if is_palindrome(substring):
                current_partition.append(substring)
                backtrack(end)
                current_partition.pop()

    backtrack(0)
    return result

if __name__ == "__main__":
    # Test cases
    print(partition("aab"))  # Output: [["a","a","b"],["aa","b"]]
    print(partition("a"))    # Output: [["a"]]
    print(partition("racecar"))  # Output: [["r","a","c","e","c","a","r"], ["r","aceca","r"], ["racecar"]]

# ------------------------------------------------------------------------
# Time Complexity: O(n * 2^n) where n is the length of the string (due to the backtracking and palindrome checks)
# Space Complexity: O(n) for the recursion stack and current_partition list
# Pattern: Backtracking - Explore all partitions and check for palindromes
# ------------------------------------------------------------------------
