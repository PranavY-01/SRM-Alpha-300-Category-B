# DSA Daily Gym | December | Week 1 | Day 3 | Problem: 19. Remove Nth Node From End of List
# ----------------------------------------------------------------------------------------
# Given the head of a linked list, remove the nth node from the end of the list and return its head.
# Constraints:
# The number of nodes in the linked list is in the range [1, 30].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def removeNthFromEnd(head, n):
    dummy = Node(0)
    dummy.next = head

    slow = dummy
    fast = dummy

    for _ in range(n + 1):
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next

if __name__ == "__main__":
    # Test cases
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    n = 2
    new_head = removeNthFromEnd(head, n)

    current = new_head
    print(f"Linked list after removing {n}th node from the end:")
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Output: 1 -> 2 -> 3 -> 5 -> None

    n = 5
    new_head = removeNthFromEnd(new_head, n)

    current = new_head
    print(f"Linked list after removing {n}th node from the end:")
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")  # Output: 2 -> 3 -> 5 -> None