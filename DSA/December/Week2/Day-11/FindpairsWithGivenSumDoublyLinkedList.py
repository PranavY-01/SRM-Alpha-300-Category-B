# DSA Daily Gym | December | Week 2 | Day 11 | Problem: Find Pairs with Given Sum in a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to find all pairs of nodes in a doubly linked list that sum up to a given value.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def findPairsWithGivenSum(head, target_sum):
    if head is None:
        return []

    pairs = []
    left = head
    right = head

    while right.next:
        right = right.next

    while left != right and left.prev != right:
        current_sum = left.data + right.data
        if current_sum == target_sum:
            pairs.append((left.data, right.data))
            left = left.next
            right = right.prev
        elif current_sum < target_sum:
            left = left.next
        else:
            right = right.prev

    return pairs

if __name__ == "__main__":
    # Testcase
    head = None
    head = Node(1)
    head.next = Node(2)
    head.next.prev = head
    head.next.next = Node(3)
    head.next.next.prev = head.next
    head.next.next.next = Node(4)
    head.next.next.next.prev = head.next.next
    head.next.next.next.next = Node(5)
    head.next.next.next.next.prev = head.next.next.next

    target_sum = 6
    pairs = findPairsWithGivenSum(head, target_sum)

    if pairs:
        print(f"Pairs with sum {target_sum}: {pairs}")
    else:
        print(f"No pairs found with sum {target_sum}.")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointer Technique - Pair Finding
# ----------------------------------------------------------------------------------------