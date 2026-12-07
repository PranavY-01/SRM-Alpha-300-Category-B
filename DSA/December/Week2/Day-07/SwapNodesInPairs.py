# DSA Daily Gym | December | Week 2 | Day 7 | Problem: 24. Swap Nodes in Pairs
# ----------------------------------------------------------------------------------------
# Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)
# Constraints:
# The number of nodes in the list is in the range [0, 100].
# 0 <= Node.val <= 100
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def swapPairs(head):
    dummy = ListNode(0)
    dummy.next = head
    current = dummy

    while current.next and current.next.next:
        first = current.next
        second = current.next.next

        # Swapping the nodes
        first.next = second.next
        second.next = first
        current.next = second

        # Move to the next pair
        current = first

    return dummy.next

if __name__ == "__main__":
    # Test cases
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))  # Represents the list 1 -> 2 -> 3 -> 4
    result = swapPairs(head)

    current = result
    while current:
        print(current.val, end=" -> ")  # Output: 2 -> 1 -> 4 -> 3 -> None
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Traversal with Node Swapping
# ------------------------------------------------------------------------