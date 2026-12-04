# DSA Daily Gym | December | Week 1 | Day 3 | Problem: 876. Middle of the Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list, return the middle node of the linked list.
# If there are two middle nodes, return the second middle node.
# Constraints:
# The number of nodes in the linked list is in the range [1, 100].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def middleNode(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

if __name__ == "__main__":
    # Test cases
    # Create a linked list: 1 -> 2 -> 3 -> 4 -> 5
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    # Find the middle node
    middle = middleNode(head)

    # Print the value of the middle node
    print("Middle node value:", middle.val)  # Output: Middle node value: 3

    # Test case with an even number of nodes: 1 -> 2 -> 3 -> 4
    head_even = Node(1)
    head_even.next = Node(2)
    head_even.next.next = Node(3)
    head_even.next.next.next = Node(4)

    # Find the middle node
    middle_even = middleNode(head_even)

    # Print the value of the middle node
    print("Middle node value (even):", middle_even.val)  # Output: Middle node value (even): 3

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1)
# Pattern: Two Pointers (Slow and Fast)
# ------------------------------------------------------------------------