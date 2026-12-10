# DSA Daily Gym | December | Week 2 | Day 10 | Problem: Insert a Node at a Given Position in a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to insert a new node at a given position in a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def insertAtPosition(head, tail, position, data):
    new_node = Node(data)

    if position <= 0:
        return head, tail

    if position == 1:
        new_node.next = head
        if head:
            head.prev = new_node
        head = new_node
        if tail is None:
            tail = new_node
        return head, tail

    current = head
    for _ in range(position - 2):
        if current is None:
            return head, tail
        current = current.next

    if current is None:
        return head, tail

    new_node.next = current.next
    new_node.prev = current

    if current.next:
        current.next.prev = new_node
    else:
        tail = new_node

    current.next = new_node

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
        print(current.data, end=" ")    # Output: 10 20 30
        current = current.next  

    position = 2
    data = 15
    head, tail = insertAtPosition(head, tail, position, data)

    print("\nList after inserting", data, "at position", position, ":")
    current = head
    while current:
        print(current.data, end=" ")   # Output: 10 15 20 30
        current = current.next
    print()

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Positional Insertion
# ----------------------------------------------------------------------------------------