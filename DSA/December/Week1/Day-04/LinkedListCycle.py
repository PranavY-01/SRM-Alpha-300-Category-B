# DSA Daily Gym | December | Week 1 | Day 4 | Problem: 141. Linked List Cycle
# ----------------------------------------------------------------------------------------
# Given head, the head of a linked list, determine if the linked list has a cycle in it.
# There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the next pointer.
# Return true if there is a cycle in the linked list. Otherwise, return false.
# Constraints:
# The number of the nodes in the list is in the range [0, 10^4].
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def hasCycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False

if __name__ == "__main__":
    # Test cases
    head = ListNode(3)
    head.next = ListNode(2)
    head.next.next = ListNode(0)
    head.next.next.next = ListNode(-4)
    head.next.next.next.next = head.next  # Create a cycle

    print("Linked list has cycle:", hasCycle(head))  # Output: True

    head_no_cycle = ListNode(1)
    head_no_cycle.next = ListNode(2)

    print("Linked list has cycle:", hasCycle(head_no_cycle))  # Output: False

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1)
# Pattern: Two Pointers (Slow and Fast)
# ------------------------------------------------------------------------