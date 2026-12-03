# DSA Daily Gym | December | Week 1 | Day 2 | Problem: Reverse a Linked List II
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list and two integers left and right where left <= right, reverse the nodes of the list from position left to position right, and return the reversed list.
# Constraints:
# The number of nodes in the linked list is in the range [1, 500].
# -500 <= Node.val <= 500
# 1 <= left <= right <= n
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def reverseBetween(head, left, right):
    if not head or left == right:
        return head

    dummy = Node(0)
    dummy.next = head
    prev = dummy

    for _ in range(left - 1):
        prev = prev.next

    current = prev.next
    next_node = None

    for _ in range(right - left + 1):
        next_node = current.next
        current.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node

    return dummy.next

if __name__ == "__main__":
    # Test cases
    # Create a linked list: 1 -> 2 -> 3 -> 4 -> 5
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    # Reverse the linked list from position 2 to 4
    new_head = reverseBetween(head, 2, 4)

    # Print the updated linked list
    current = new_head
    while current is not None:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Output: 1 -> 4 -> 3 -> 2 -> 5 -> None

    # Test case with left and right being the same
    head_same = Node(1)
    head_same.next = Node(2)
    head_same.next.next = Node(3)

    new_head_same = reverseBetween(head_same, 2, 2)

    current_same = new_head_same
    while current_same is not None:
        print(current_same.val, end=" -> ")
        current_same = current_same.next
    print("None")  # Output: 1 -> 2 -> 3 -> None

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1)
# Pattern: Linked List Reversal
# ------------------------------------------------------------------------