# DSA Daily Gym | December | Week 2 | Day 9 | Problem: Reverse a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to reverse a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def reverseDLL(head):
    current = head
    new_head = None

    while current:
        original_next = current.next

        current.next = current.prev
        current.prev = original_next

        new_head = current
        current = original_next

    return new_head

if __name__ == "__main__":
    # Testcase
    head = None
    head = Node(10)
    head.next = Node(20)
    head.next.prev = head
    head.next.next = Node(30)
    head.next.next.prev = head.next

    print("Original List:")
    current = head
    while current:
        print(current.data, end=" <-> ")
        current = current.next
    print("None")

    head = reverseDLL(head)
    print("Reversed List:")

    current = head
    while current:
        print(current.data, end=" <-> ")
        current = current.next
    print("None")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Reverse
# ----------------------------------------------------------------------------------------