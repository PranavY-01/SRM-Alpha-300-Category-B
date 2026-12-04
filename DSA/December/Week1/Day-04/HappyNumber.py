# DSA Daily Gym | December | Week 1 | Day 4 | Problem: 202. Happy Number
# ----------------------------------------------------------------------------------------
# Write an algorithm to determine if a number n is happy.
# A happy number is a number defined by the following process:
# Starting with any positive integer, replace the number by the sum of the squares of its digits.
# Repeat the process until the number equals 1 (where it will stay), or it loops endlessly in a cycle that does not include 1.
# Those numbers for which this process ends in 1 are happy.
# Return true if n is a happy number, and false if not.
# Constraints:
# 1 <= n <= 2^31 - 1
# ----------------------------------------------------------------------------------------

def isHappy(n):
    def get_next(number):
        total_sum = 0
        while number > 0:
            digit = number % 10
            total_sum += digit ** 2
            number //= 10
        return total_sum

    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = get_next(n)

    return n == 1

if __name__ == "__main__":
    # Test cases
    test_cases = [19, 2, 7, 1, 4]
    for n in test_cases:
        result = isHappy(n)
        print(f"Is {n} a happy number? {result}")

# ------------------------------------------------------------------------
# Time Complexity: O(log n), where n is the input number. 
# Space Complexity: O(log n)
# Pattern: Hash Set to detect cycles
# ------------------------------------------------------------------------