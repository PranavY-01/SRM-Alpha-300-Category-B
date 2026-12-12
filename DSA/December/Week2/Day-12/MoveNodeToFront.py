# DSA Daily Gym | December | Week 2 | Day 12 | Problem: Move a Node to the Front of a Doubly Linked List
# ----------------------------------------------------------------------------------------
# Given a doubly linked list and a node, move the given node to the front of the list. 
# The node is guaranteed to be present in the list.
# Constraints:
# 1. The doubly linked list can have any number of nodes, including zero.
# 2. The node to be moved is guaranteed to be present in the list.
# 3. The node to be moved is not the head of the list.
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

def frontMover(node, head):
    if node is head:
        return head  # Node is already at the front

    if node.prev:
        node.prev.next = node.next
    if node.next:
        node.next.prev = node.prev

    node.prev = None
    node.next = head
    head.prev = node

    return node  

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

    node_to_move = second 
    new_head = frontMover(node_to_move, head)

    print("\nList after moving node with value", node_to_move.value, "to the front:")
    current = new_head
    while current:
        print(current.value, end=" ")
        current = current.next

# ----------------------------------------------------------------------------------------
# Time Complexity: O(1) - The operation of moving a node to the front is done in constant time.
# Space Complexity: O(1) 
# Pattern: DLL Manipulation
# ----------------------------------------------------------------------------------------
