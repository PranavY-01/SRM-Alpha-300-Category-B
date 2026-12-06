# DSA Daily Gym | December | Week 2 | Day 6 | Problem: 203. Remove Linked List Elements
# ----------------------------------------------------------------------------------------
# Given the head of a linked list and an integer val, remove all the nodes of the linked list that has Node.val == val, and return the new head.
# Constraints:
# The number of nodes in the list is in the range [0, 10^4].
# 1 <= Node.val <= 50
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def removeElements(head, val):
    dummy = ListNode(0)
    dummy.next = head
    current = dummy

    while current.next:
        if current.next.val == val:
            current.next = current.next.next  # Skip the node with the target value
        else:
            current = current.next  # Move to the next node

    return dummy.next

if __name__ == "__main__":
    # Test cases
    head = ListNode(1, ListNode(2, ListNode(6, ListNode(3, ListNode(4, ListNode(5, ListNode(6)))))))  # Represents the list 1 -> 2 -> 6 -> 3 -> 4 -> 5 -> 6
    val = 6
    result = removeElements(head, val)

    current = result
    while current:
        print(current.val, end=" -> ")  # Output: 1 -> 2 -> 3 -> 4 -> 5 -> None
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Traversal with Node Removal
# ------------------------------------------------------------------------