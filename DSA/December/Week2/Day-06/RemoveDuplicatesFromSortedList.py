# DSA Daily Gym | December | Week 2 | Day 6 | Problem: 83. Remove Duplicates from Sorted List
# ----------------------------------------------------------------------------------------
# Given the head of a sorted linked list, delete all duplicates such that each element appears only once. Return the linked list sorted as well.
# Constraints:
# The number of nodes in the list is in the range [0, 300].
# -100 <= Node.val <= 100
# The list is guaranteed to be sorted in ascending order.
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def deleteDuplicates(head):
    current = head
    while current and current.next:
        if current.val == current.next.val:
            current.next = current.next.next  # Skip the duplicate node
        else:
            current = current.next  # Move to the next distinct node
    return head

if __name__ == "__main__":
    # Test cases
    head = ListNode(1, ListNode(1, ListNode(2)))  # Represents the list 1 -> 1 -> 2
    result = deleteDuplicates(head)  # Should represent the list 1 -> 2

    current = result
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Traversal with Duplicate Removal
# ------------------------------------------------------------------------