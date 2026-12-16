# DSA Daily Gym | December | Week 3 | Day 15 | Problem: Design Circular Linked List
# ----------------------------------------------------------------------------------------
# Design your implementation of the circular linked list. A circular linked list is a linked list where all nodes are connected in a cycle.
# For a circular linked list, we can choose to use a singly or doubly linked list
# Implement the CircularLinkedList class:
# 1. CircularLinkedList() Initializes the CircularLinkedList object.
# 2. void insert_end(int data) Inserts a node of value data at the end of the circular linked list.
# 3. void display() Displays the elements of the circular linked list in order, starting from the head node. If the list is empty, it should print "Empty list".
# Constraints:
# 0 <= index, val <= 1000
# The number of nodes in the list is not more than 1000.
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_end(self, data):
        node = Node(data)

        if self.head is None:
            self.head = self.tail = node
            node.next = self.head
        else:
            self.tail.next = node
            self.tail = node
            self.tail.next = self.head

    def display(self):
        if self.head is None:
            print("Empty list")
            return

        current = self.head

        while True:
            print(current.val, end=" ")
            current = current.next

            if current == self.head:
                break

        print()

if __name__ == "__main__":
    # Test case
    cll = CircularLinkedList()

    cll.insert_end(1)
    cll.insert_end(2)
    cll.insert_end(3)
    cll.insert_end(4)

    print("Circular Linked List:")
    cll.display()  # Output: 1 2 3 4

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Pattern: Circular Linked List - Implementation
# ----------------------------------------------------------------------------------------