# DSA Daily Gym | December | Week 3 | Day 15 | Problem: Count Nodes in a Circular Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a circular linked list, count the number of nodes in the list.
# A circular linked list is a linked list where all nodes are connected in a cycle.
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

    def count_nodes(self):
        if self.head is None:
            return 0

        count = 1
        current = self.head

        while current.next != self.head:
            count += 1
            current = current.next

        return count

if __name__ == "__main__":
    # Test cases
    cll = CircularLinkedList()

    cll.insert_end(1)
    cll.insert_end(2)
    cll.insert_end(3)
    cll.insert_end(4)

    print("Number of nodes in the circular linked list:", cll.count_nodes())

    e_cll = CircularLinkedList()
    print("Number of nodes in the empty circular linked list:", e_cll.count_nodes())

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Circular Linked List - Count Nodes
# ----------------------------------------------------------------------------------------