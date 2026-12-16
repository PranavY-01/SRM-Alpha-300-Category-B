# DSA Daily Gym | December | Week 3 | Day 15 | Problem: 708. Insert in a Sorted Circular Linked List
# ----------------------------------------------------------------------------------------
# Given a node from a Circular Linked List which is sorted in ascending order, write a function to insert a value insertVal into the list such that it remains a sorted circular list. The given node can be a reference to any single node in the list, and may not necessarily be the smallest value in the circular list.
# If there are multiple suitable places for insertion, you may choose any place to insert the new value. After the insertion, the circular list should remain sorted.
# If the list is empty (i.e., given node is null), you should create a new single circular list and return the reference to that single node. Otherwise, you should return the original given node.
# Constraints:
# The number of nodes in the list is in the range [0, 5 * 10^4].
# -10^6 <= Node.val, insertVal <= 10^6
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insertSorted(self, node, insertVal):
        new_node = Node(insertVal)

        if not node:
            new_node.next = new_node
            return new_node

        current = node

        while True:
            if (current.val <= insertVal <= current.next.val) or \
               (current.val > current.next.val and (insertVal >= current.val or insertVal <= current.next.val)):
                
                new_node.next = current.next
                current.next = new_node
                return node

            current = current.next

            if current == node:
                break

        new_node.next = current.next
        current.next = new_node

if __name__ == "__main__":
    # Test cases
    cll = CircularLinkedList()

    cll.head = Node(10)
    cll.head.next = Node(30)
    cll.head.next.next = Node(40)
    cll.head.next.next.next = cll.head  # Making it circular

    cll.insertSorted(cll.head, 20)

    # Display the circular linked list after insertion
    current = cll.head  
    for i in range(5):  # Displaying 5 nodes to show the circular nature
        print(current.val, end=" ")
        current = current.next

    new_head = cll.insertSorted(cll.head, 50)

    current = new_head
    for i in range(6):  
        print(current.val, end=" ")
        current = current.next

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Circular Linked List - Insert in a Sorted CLL
# ----------------------------------------------------------------------------------------

