# DSA Daily Gym | December | Week 1 | Day 1 | Problem: Insert a Node at the Head of a Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list and an integer val, insert a new node with the value val at the head of the linked list. Return the new head of the linked list.
# Constraints:
# The number of nodes in the linked list is in the range [0, 1000].
# -1000 <= Node.val <= 1000
# -1000 <= val <= 1000
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def insertAtHead(head, val):
    new_node = Node(val)
    new_node.next = head
    return new_node

if __name__ == "__main__":
    # Test cases
    # Create a linked list: 2 -> 3 -> 4
    head = Node(2)
    head.next = Node(3)
    head.next.next = Node(4)

    # Insert a new node with value 1 at the head
    new_head = insertAtHead(head, 1)

    # Print the updated linked list
    current = new_head
    while current is not None:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Output: 1 -> 2 -> 3 -> 4 -> None

    # Test case with an empty linked list
    empty_head = None
    new_head_empty = insertAtHead(empty_head, 5)

    # Print the updated linked list
    current_empty = new_head_empty
    while current_empty is not None:
        print(current_empty.val, end=" -> ")
        current_empty = current_empty.next
    print("None")  # Output: 5 -> None