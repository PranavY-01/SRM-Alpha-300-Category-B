# DSA Daily Gym | December | Week 2 | Day 7 | Problem: 328. Odd Even Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list, group all the nodes with odd indices together followed by the nodes with even indices, and return the reordered list.
# The first node is considered odd, and the second node is even, and so on.
# Constraints:
# The number of nodes in the list is in the range [0, 10^4].
# -10^6 <= Node.val <= 10^6
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def oddEvenList(head):
    if not head or not head.next:
        return head

    odd = head
    even = head.next
    even_head = even

    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next

    odd.next = even_head
    return head

if __name__ == "__main__":
    # Test cases
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))  # Represents the list 1 -> 2 -> 3 -> 4 -> 5
    result = oddEvenList(head)

    current = result
    while current:
        print(current.val, end=" -> ")  # Output: 1 -> 3 -> 5 -> 2 -> 4 -> None
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Traversal with Odd-Even Reordering
# ------------------------------------------------------------------------