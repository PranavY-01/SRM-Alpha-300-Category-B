# DSA Daily Gym | December | Week 2 | Day 10 | Problem: 237. Delete Node in a Linked List
# ----------------------------------------------------------------------------------------
# There is a doubly-linked list head and we want to delete a node node in it. 
# You are given the node to be deleted node. You will not be given access to the first node of head.
# All the values of the linked list are unique, and it is guaranteed that the given node node is not the last node in the linked list.
# Implement a function to delete the given node from the linked list.
# Constraints:
# 1. The number of nodes in the list is in the range [2, 1000].
# 2. -1000 <= Node.val <= 1000
# 3. The value of each node in the list is unique.
# 4. The node to be deleted is in the list and is not a tail node.
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def delete_node(node):
    if node is None:
        return

    if node.prev:
        node.prev.next = node.next

    if node.next:
        node.next.prev = node.prev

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
        print(current.data, end=" ")
        current = current.next

    target = head.next  
    delete_node(target)

    print("\nList after deleting node:")
    current = head
    while current:
        print(current.data, end=" ")
        current = current.next

# ----------------------------------------------------------------------------------------
# Time Complexity: O(1). Deletion happens in constant time
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Delete Node
# ----------------------------------------------------------------------------------------