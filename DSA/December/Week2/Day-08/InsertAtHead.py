# DSA Daily Gym | December | Week 2 | Day 8 | Problem: Insert at Head of Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to insert a new node at the head of a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def insertAtHead(head, value):
    new_node = Node(value)

    if head is None:
        return new_node

    new_node.next = head
    head.prev = new_node

    head = new_node

    return head

if __name__ == "__main__":
    # Example usage:
    head = None
    head = insertAtHead(head, 10)
    head = insertAtHead(head, 20)
    head = insertAtHead(head, 30)

    # Print the list
    current = head
    while current:
        print(current.data, end=" <-> ")
        current = current.next
    print("None")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(1)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Add at Head
# ----------------------------------------------------------------------------------------