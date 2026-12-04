# DSA Daily Gym | December | Week 1 | Day 3 | Problem: Nth Node From End of Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a linked list, return the nth node from the end of the list.
# Constraints:
# The number of nodes in the linked list is in the range [1, 100].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def nthNodeFromEnd(head, n):

    first = second = head
    for _ in range(n):
        if first is None:
            return None  # If n is greater than the length of the list
        first = first.next

    while first:
        first = first.next
        second = second.next

    return second

if __name__ == "__main__":
    # Test cases
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    n = 2
    nth_node = nthNodeFromEnd(head, n)

    if nth_node:
        print(f"{n}th node from the end value:", nth_node.val)  # Output: 4
    else:
        print(f"{n}th node from the end does not exist.")

    n = 6
    nth_node = nthNodeFromEnd(head, n)

    if nth_node:
        print(f"{n}th node from the end value:", nth_node.val)
    else:
        print(f"{n}th node from the end does not exist.")  # Output: 6th node from the end does not exist.

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1)
# Pattern: Two Pointers (Fast and Slow)
# ------------------------------------------------------------------------