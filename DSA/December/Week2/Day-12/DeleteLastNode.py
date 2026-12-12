# DSA Daily Gym | December | Week 2 | Day 12 | Problem: Delete the Last Node of a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Given a doubly linked list, delete the last node of the list.
# Constraints:
# 1. The doubly linked list can have any number of nodes, including zero.
# 2. If the list is empty, do nothing.
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

def deleteLastNode(head):
    if head is None:
        return None  
    
    if head.next is None:
        return None  

    current = head
    while current.next is not None:
        current = current.next  # Traverse to the last node

    if current.prev:
        current.prev.next = None

    return head  

if __name__ == "__main__":
    # Testcase
    head = Node(1)
    second = Node(2)
    third = Node(3)

    head.next = second
    second.prev = head
    second.next = third
    third.prev = second

    print("Original list:")
    current = head
    while current:
        print(current.value, end=" ")
        current = current.next

    new_head = deleteLastNode(head)

    print("\nList after deleting the last node:")
    current = new_head
    while current:
        print(current.value, end=" ")
        current = current.next

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Pattern: Doubly Linked List Manipulation - Deletion
# ----------------------------------------------------------------------------------------
