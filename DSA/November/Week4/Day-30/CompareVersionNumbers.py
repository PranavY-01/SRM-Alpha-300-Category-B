# DSA Daily Gym | November | Week 3 | Day 30 | Problem: 165. Compare Version Numbers
# ----------------------------------------------------------------------------------------
# Given two version strings, version1 and version2, compare them. A version string consists of revisions separated by dots '.'. 
# The value of the revision is its integer conversion ignoring leading zeros.
# To compare version strings, compare their revision values in left-to-right order. If one of the version strings has fewer revisions, treat the missing revision values as 0.
# Constraints:
# 1 <= version1.length, version2.length <= 500
# version1 and version2 only contain digits and '.'.
# version1 and version2 are valid version numbers.
# ----------------------------------------------------------------------------------------

def compareVersion(version1, version2):
    parts1 = version1.split(".")
    parts2 = version2.split(".")

    n = len(parts1)
    m = len(parts2)

    total = max(n, m)

    for i in range(total):
        if i < n:
            num1 = int(parts1[i])
        else:
            num1 = 0

        if i < m:
            num2 = int(parts2[i])
        else:
            num2 = 0

        if num1 > num2:
            return 1

        if num1 < num2:
            return -1

    return 0

if __name__ == "__main__":
    # Test cases
    version1 = "1.01"
    version2 = "1.001"
    print(compareVersion(version1, version2))  # Output: 0

    version1 = "1.0"
    version2 = "1.0.0"
    print(compareVersion(version1, version2))  # Output: 0

    version1 = "0.1"
    version2 = "1.1"
    print(compareVersion(version1, version2))  # Output: -1

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n + m), where n is the length of version1 and m is the length of version2
# Space Complexity: O(n + m), for storing the split parts of version1 and version2
# Pattern: String Manipulation - Split and Compare
# ----------------------------------------------------------------------------------------