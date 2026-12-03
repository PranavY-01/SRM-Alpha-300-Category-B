# DSA Daily Gym | December | Week 1 | Day 1 | Problem: Count Nodes in a Linked List
# ----------------------------------------------------------------------------------------
# Given a linked list, count the number of nodes in it.
# Return the count.
# Constraints:
# The number of nodes in the linked list is in the range [0, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def countNodes(head):
    count = 0
    current = head

    while current is not None:
        count += 1
        current = current.next

    return count

if __name__ == "__main__":
    # Test cases
    # Create a linked list: 1 -> 2 -> 3 -> 4 -> 5
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    # Count the number of nodes in the linked list
    result = countNodes(head)
    print("Number of nodes in the linked list:", result)  # Output: 5

    # Test case with an empty linked list
    empty_head = None
    result_empty = countNodes(empty_head)
    print("Number of nodes in the empty linked list:", result_empty)  # Output: 0