# DSA Daily Gym | December | Week 2 | Day 8 | Problem: Design Doubly Linked List
# ----------------------------------------------------------------------------------------
# Design the implementation of a doubly linked list.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def getNode(self, index):
        if index < 0 or index >= self.size:
            return None

        if index < self.size // 2:
            current = self.head

            for _ in range(index):
                current = current.next
        else:
            current = self.tail

            for _ in range(self.size - 1 - index):
                current = current.prev

        return current

    def get(self, index):
        node = self.getNode(index)

        if node is None:
            return -1

        return node.val

    def addAtHead(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

    def addAtTail(self, val):
        new_node = Node(val)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def addAtIndex(self, index, val):
        if index < 0:
            index = 0

        if index > self.size:
            return

        if index == 0:
            self.addAtHead(val)
            return

        if index == self.size:
            self.addAtTail(val)
            return

        current = self.getNode(index)
        new_node = Node(val)

        previous = current.prev

        new_node.prev = previous
        new_node.next = current

        previous.next = new_node
        current.prev = new_node

        self.size += 1

    def deleteAtIndex(self, index):
        node = self.getNode(index)

        if node is None:
            return

        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        self.size -= 1

if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.addAtHead(1)
    dll.addAtTail(2)
    dll.addAtIndex(1, 3)  # List becomes 1 <-> 3 <-> 2
    print(dll.get(1))     # Output: 3
    dll.deleteAtIndex(1)  # List becomes 1 <-> 2
    print(dll.get(1))     # Output: 2

# ----------------------------------------------------------------------------------------
