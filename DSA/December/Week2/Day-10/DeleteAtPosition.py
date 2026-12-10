# DSA Daily Gym | December | Week 2 | Day 10 | Problem: Delete a Node at a Given Position in a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to delete a node at a given position in a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def deleteAtPosition(head, tail, position):
    if head is None or position <= 0:
        return head, tail

    current = head

    for _ in range(position - 1):
        if current is None:
            return head, tail
        current = current.next

    if current is None:
        return head, tail

    previous = current.prev
    next_node = current.next

    if previous:
        previous.next = next_node
    else:
        head = next_node

    if next_node:
        next_node.prev = previous
    else:
        tail = previous

    return head, tail

if __name__ == "__main__":
    # Testcase
    head = None
    head = Node(10)
    head.next = Node(20)
    head.next.prev = head
    head.next.next = Node(30)
    head.next.next.prev = head.next

    tail = head
    while tail.next:
        tail = tail.next

    print("Original List:")
    current = head
    while current:
        print(current.data, end=" ")    
        current = current.next          # Output: 10 20 30

    position_to_delete = 2
    head, tail = deleteAtPosition(head, tail, position_to_delete)

    print("\nList after deleting node at position", position_to_delete, ":")
    current = head
    while current:
        print(current.data, end=" ")    
        current = current.next          # Output: 10 30

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Positional Deletion
# ----------------------------------------------------------------------------------------