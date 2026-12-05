# DSA Daily Gym | December | Week 1 | Day 5 | Problem: 2. Add Two Numbers (Linked List Approach)
# ----------------------------------------------------------------------------------------
# You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.
# You may assume the two numbers do not contain any leading zero, except the number 0 itself.
# Constraints:
# The number of nodes in each linked list is in the range [1, 100].
# 0 <= Node.val <= 9
# It is guaranteed that the list represents a number that does not have leading zeros.
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def addTwoNumbers(l1, l2):
    dummy = ListNode()
    current = dummy
    carry = 0

    while l1 or l2 or carry:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0

        total = val1 + val2 + carry
        carry = total // 10
        current.next = ListNode(total % 10)
        current = current.next

        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next

    return dummy.next

if __name__ == "__main__":
    # Test cases
    l1 = ListNode(2, ListNode(4, ListNode(3)))  # Represents the number 342
    l2 = ListNode(5, ListNode(6, ListNode(4)))  # Represents the number 465
    result = addTwoNumbers(l1, l2)  # Should represent the number 807

    current = result
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(max(n, m)), where n and m are the lengths of the two linked lists.
# Space Complexity: O(max(n, m)) for the new linked list.
# Pattern: Linked List Traversal with Carry Handling
# ------------------------------------------------------------------------