# DSA Daily Gym | December | Week 2 | Day 6 | Problem: 82. Remove Duplicates from Sorted List II
# ----------------------------------------------------------------------------------------
# Given the head of a sorted linked list, delete all nodes that have duplicate numbers, leaving only distinct numbers from the original list. Return the linked list sorted as well.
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
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    current = head

    while current:
        if current.next and current.val == current.next.val:
            while current.next and current.val == current.next.val:
                current = current.next
            prev.next = current.next
        else:
            prev = prev.next
        current = current.next

    return dummy.next

if __name__ == "__main__":
    # Test cases
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(3, ListNode(4, ListNode(4, ListNode(5)))))))  # Represents the list 1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5
    result = deleteDuplicates(head)  

    current = result
    while current:
        print(current.val, end=" -> ")      # Output: 1 -> 2 -> 5 -> None
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Traversal with Duplicate Removal
# ------------------------------------------------------------------------