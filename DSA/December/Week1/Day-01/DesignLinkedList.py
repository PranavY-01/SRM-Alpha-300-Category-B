# DSA Daily Gym | December | Week 1 | Day 1 | Problem: 707. Design Singly Linked List
# ----------------------------------------------------------------------------------------
# Design your implementation of the linked list. You have to use a singly linked list. A node in a singly linked list should have two attributes: val and next. val is the value of the current node, and next is a pointer/reference to the next node. If you want to use the doubly linked list, you will need one more attribute prev to indicate the previous node in the linked list. Assume all nodes in the linked list are 0-indexed.
# Implement the MyLinkedList class:
# 1. MyLinkedList() Initializes the MyLinkedList object.
# 2. int get(int index) Get the value of the index-th node in the linked list. If the index is invalid, return -1.
# 3. void addAtHead(int val) Add a node of value val before the first element of the linked list. After the insertion, the new node will be the first node of the linked list.
# 4. void addAtTail(int val) Append a node of value val as the last element of the linked list.
# 5. void addAtIndex(int index, int val) Add a node of value val before the index-th node in the linked list. If index equals the length of the linked list, the node will be appended to the end of the linked list. If index is greater than the length, the node will not be inserted.
# 6. void deleteAtIndex(int index) Delete the index-th node in the linked list, if the index is valid.
# Constraints:
# 0 <= index, val <= 1000
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None


class MyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index):
        if index < 0 or index >= self.size:
            return -1

        current = self.head

        for _ in range(index):
            current = current.next

        return current.val

    def addAtHead(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def addAtTail(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = new_node

        self.size += 1

    def addAtIndex(self, index, val):
        if index < 0:
            index = 0

        if index > self.size:
            return

        if index == 0:
            self.addAtHead(val)
            return

        new_node = Node(val)
        current = self.head

        for _ in range(index - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return

        if index == 0:
            self.head = self.head.next
        else:
            current = self.head

            for _ in range(index - 1):
                current = current.next

            current.next = current.next.next

        self.size -= 1

if __name__ == "__main__":
    # Test cases
    linked_list = MyLinkedList()
    linked_list.addAtHead(1)
    linked_list.addAtTail(3)
    linked_list.addAtIndex(1, 2)  # linked list becomes 1->2->3
    print(linked_list.get(1))      # returns 2
    linked_list.deleteAtIndex(1)   # now the linked list is 1->3
    print(linked_list.get(1))      # returns 3