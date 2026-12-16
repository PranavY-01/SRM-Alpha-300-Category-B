# DSA Daily Gym | December | Week 3 | Day 16 | Problem: Delete Node in a Circular Linked List
# -------------------------------------------------------------------------------------------
# Given a node in a circular linked list, delete that node from the list.
# Constraints:
# 0 <= index, val <= 1000
# The number of nodes in the list is not more than 1000.
# -------------------------------------------------------------------------------------------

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

    def delete_node(self, node_to_delete):
        if self.head is None:
            return

        if self.head == node_to_delete:
            if self.head == self.tail:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
                self.tail.next = self.head
            return

        current = self.head
        while current.next != self.head:
            if current.next == node_to_delete:
                current.next = node_to_delete.next
                if node_to_delete == self.tail:
                    self.tail = current
                return
            current = current.next

if __name__ == "__main__":
    # Test cases
    cll = CircularLinkedList()

    cll.insert_end(1)
    cll.insert_end(2)
    cll.insert_end(3)
    cll.insert_end(4)

    print("Original circular linked list:")
    current = cll.head
    for _ in range(cll.count_nodes()):
        print(current.val, end=" ")
        current = current.next
    print()

    node_to_delete = cll.head.next.next  # Node with value 3
    cll.delete_node(node_to_delete)

    print("Circular linked list after deleting:")
    current = cll.head
    for _ in range(cll.count_nodes()):
        print(current.val, end=" ")
        current = current.next
    print()

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Circular Linked List - Delete Node
# ----------------------------------------------------------------------------------------