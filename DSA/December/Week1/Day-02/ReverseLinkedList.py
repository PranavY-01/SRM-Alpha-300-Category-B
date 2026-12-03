# DSA Daily Gym | December | Week 1 | Day 2 | Problem: Reverse a Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list, reverse the list and return the new head.
# Constraints:
# The number of nodes in the linked list is in the range [0, 1000].
# -1000 <= Node.val <= 1000
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def reverseList(head):
    prev = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev

if __name__ == "__main__":
    # Test cases
    # Create a linked list: 1 -> 2 -> 3 -> 4 -> 5
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    # Reverse the linked list
    new_head = reverseList(head)

    # Print the reversed linked list
    current = new_head
    while current is not None:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Output: 5 -> 4 -> 3 -> 2 -> 1 -> None

    # Test case with an empty linked list
    empty_head = None
    new_head_empty = reverseList(empty_head)

    # Print the reversed linked list
    current_empty = new_head_empty
    while current_empty is not None:
        print(current_empty.val, end=" -> ")
        current_empty = current_empty.next
    print("None")  # Output: None

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list. We traverse the entire list once to reverse it.
# Space Complexity: O(1)
# Pattern: Linked List Reversal
# ------------------------------------------------------------------------