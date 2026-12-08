# DSA Daily Gym | December | Week 2 | Day 8 | Problem: Insert at Tail of Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to insert a new node at the tail of a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def insertAtTail(head, value):
    new_node = Node(value)

    if head is None:
        return new_node

    current = head

    while current.next:
        current = current.next

    current.next = new_node
    new_node.prev = current

    return head

if __name__ == "__main__":
    # Example usage:
    head = None
    head = insertAtTail(head, 10)
    head = insertAtTail(head, 20)
    head = insertAtTail(head, 30)

    # Print the list
    current = head
    while current:
        print(current.data, end=" <-> ")
        current = current.next
    print("None")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Add at Tail
# ----------------------------------------------------------------------------------------