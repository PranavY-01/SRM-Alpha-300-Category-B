# DSA Daily Gym | December | Week 2 | Day 7 | Problem: 234. Palindrome Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list, return true if it is a palindrome or false otherwise.
# Constraints:
# The number of nodes in the list is in the range [1, 10^5].
# 0 <= Node.val <= 9
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def isPalindrome(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    prev = None
    while slow:
        next_node = slow.next
        slow.next = prev
        prev = slow
        slow = next_node

    left, right = head, prev
    while right:  
        if left.val != right.val:
            return False
        left = left.next
        right = right.next

    return True

if __name__ == "__main__":
    # Test cases
    head1 = ListNode(1, ListNode(2, ListNode(2, ListNode(1))))  # Represents the list 1 -> 2 -> 2 -> 1
    print(isPalindrome(head1))  # Output: True

    head2 = ListNode(1, ListNode(2))  # Represents the list 1 -> 2
    print(isPalindrome(head2))  # Output: False

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Traversal - Two Pointer Technique with Reversal
# ------------------------------------------------------------------------