# DSA Daily Gym | December | Week 2 | Day 11 | Problem: Palindrome Doubly Linked List
# ----------------------------------------------------------------------------------------
# Implement a function to check if a given doubly linked list is a palindrome.
# Constraints:
# 1. All values will be in the range of [1, 1000].
# 2. The number of calls to the methods will be in the range of [1, 1000].
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def isPalindrome(head):
    if head is None:
        return True

    tail = head
    while tail.next:
        tail = tail.next

    left = head
    right = tail

    while left != right and left.prev != right:
        if left.data != right.data:
            return False
        left = left.next
        right = right.prev

    return True

if __name__ == "__main__":
    # Testcase
    head = None
    head = Node(1)
    head.next = Node(2)
    head.next.prev = head
    head.next.next = Node(3)
    head.next.next.prev = head.next
    head.next.next.next = Node(2)
    head.next.next.next.prev = head.next.next
    head.next.next.next.next = Node(1)
    head.next.next.next.next.prev = head.next.next.next

    print("Original List:")
    current = head
    while current:
        print(current.data, end=" ")
        current = current.next

    if isPalindrome(head):
        print("\nThe doubly linked list is a palindrome.")
    else:
        print("\nThe doubly linked list is not a palindrome.")

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointer Technique
# ----------------------------------------------------------------------------------------
