# DSA Daily Gym | December | Week 1 | Day 5 | Problem: 369. Plus One Linked List
# ----------------------------------------------------------------------------------------
# Given a non-empty linked list representing a non-negative integer, plus one to the integer.
# The digits are stored such that the most significant digit is at the head of the list, and each of their nodes contains a single digit. You may assume the integer does not contain any leading zero, except the number 0 itself.
# Constraints:
# The number of nodes in the linked list is in the range [1, 100].
# 0 <= Node.val <= 9
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def plusOne(head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    carry = 1
    current = prev
    while current and carry:
        current.val += carry
        carry = current.val // 10
        current.val %= 10
        if not current.next and carry:
            current.next = ListNode(carry)
            carry = 0
        current = current.next

    prev = None
    current = prev
    while prev:
        next_node = prev.next
        prev.next = current
        current = prev
        prev = next_node

    return current

if __name__ == "__main__":
    # Test cases
    head = ListNode(1, ListNode(2, ListNode(3)))  # Represents the number 123
    result = plusOne(head)  # Should represent the number 124

    current = result
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1) (in-place modification)
# Pattern: Linked List Reversal and Traversal with Carry Handling
# ------------------------------------------------------------------------