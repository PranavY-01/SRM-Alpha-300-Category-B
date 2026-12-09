# DSA Daily Gym | December | Week 2 | Day 9 | Problem: Delete Nth Node from the End of a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to delete the Nth node from the end of a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def deleteNthFromEnd(head, tail, n):
    if head is None or n <= 0:
        return head, tail

    current = tail

    for _ in range(n - 1):
        if current is None:
            return head, tail

        current = current.prev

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
        print(current.data, end=" <-> ")
        current = current.next
    print("None")

    n = 2
    head, tail = deleteNthFromEnd(head, tail, n)

    print(f"List after deleting {n}th node from the end:")
    current = head
    while current:
        print(current.data, end=" <-> ")
        current = current.next
    print("None")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Delete Nth Node from the End
# ----------------------------------------------------------------------------------------