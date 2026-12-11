# DSA Daily Gym | December | Week 2 | Day 11 | Problem: Find Triplet with Given Sum in a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to find all triplets of nodes in a doubly linked list that sum up to a given value.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def findTriplets(head, tail, target):
    triplets = []
    current = head

    while current and current.next and current.next.next:
        left = current.next
        right = tail

        while left != right and left.prev != right:
            total = current.data + left.data + right.data

            if total == target:
                triplets.append(
                    (current.data, left.data, right.data)
                )
                left = left.next
                right = right.prev

            elif total < target:
                left = left.next

            else:
                right = right.prev

        current = current.next

    return triplets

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

    tail = head
    while tail and tail.next:
        tail = tail.next

    target_sum = 9
    triplets = findTriplets(head, tail, target_sum)

    if triplets:
        print(f"Triplets with sum {target_sum}: {triplets}")
    else:
        print(f"No triplets found with sum {target_sum}.")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n^2)
# Space Complexity: O(1)
# Pattern: Two Pointer Technique - Triplet Finding
# ----------------------------------------------------------------------------------------