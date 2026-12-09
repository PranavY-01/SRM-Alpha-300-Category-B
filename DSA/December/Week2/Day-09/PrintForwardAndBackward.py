# DSA Daily Gym | December | Week 2 | Day 9 | Problem: Print Forward and Backward in a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to print the elements of a doubly linked list in both forward and backward order.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def printDLLForward(head):
    current = head

    while current:
        print(current.data, end=" ")
        current = current.next

    print()

def printDLLBackward(tail):
    current = tail

    while current:
        print(current.data, end=" ")
        current = current.prev

    print()

if __name__ == "__main__":
    # Testcase
    head = None
    head = Node(10)
    head.next = Node(20)
    head.next.prev = head
    head.next.next = Node(30)
    head.next.next.prev = head.next

    print("Forward Order:")
    printDLLForward(head)       # Output: 10 20 30

    tail = head
    while tail.next:
        tail = tail.next

    print()

    print("Backward Order:") 
    printDLLBackward(tail)      # Output: 30 20 10

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Print Forward and Backward
# ----------------------------------------------------------------------------------------