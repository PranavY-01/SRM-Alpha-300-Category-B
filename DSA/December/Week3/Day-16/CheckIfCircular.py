# DSA Daily Gym | December | Week 3 | Day 16 | Problem: Check if a Linked List is Circular
# -------------------------------------------------------------------------------------------
# Given the head of a linked list, determine if it is circular. A linked list is circular if it has a cycle.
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

def is_circular(head):

    if head is None:
        return False

    slow = head
    fast = head

    while fast is not None and fast.next is not None:

        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            break

    else:
        return False

    slow = head

    while slow != fast:
        slow = slow.next
        fast = fast.next

    return slow == head

if __name__ == "__main__":
    # Test cases
    cll = CircularLinkedList()

    cll.insert_end(1)
    cll.insert_end(2)
    cll.insert_end(3)
    cll.insert_end(4)

    cll.tail.next = cll.head

    print("Is the linked list circular?", is_circular(cll.head))

# -------------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Slow and Fast Pointer Technique
# -------------------------------------------------------------------------------------------