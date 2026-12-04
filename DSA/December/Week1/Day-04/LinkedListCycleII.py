# DSA Daily Gym | December | Week 1 | Day 4 | Problem: 142. Linked List Cycle II
# ----------------------------------------------------------------------------------------
# Given the head of a linked list, return the node where the cycle begins. If there is no cycle, return null.
# There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the next pointer.
# To represent a cycle in the given linked list, we use an integer pos which represents the position (0-indexed) in the linked list where tail connects to. If pos is -1, then there is no cycle in the linked list.
# Constraints:
# The number of the nodes in the list is in the range [0, 10^4].
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def detectCycle(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            # Cycle detected, find the entry point
            entry = head
            while entry is not slow:
                entry = entry.next
                slow = slow.next
            return entry

    return None

if __name__ == "__main__":
    # Test cases
    head = ListNode(3)
    head.next = ListNode(2)
    head.next.next = ListNode(0)
    head.next.next.next = ListNode(-4)
    head.next.next.next.next = head.next  # Create a cycle

    cycle_node = detectCycle(head)
    if cycle_node:
        print("Cycle begins at node with value:", cycle_node.val)  # Output: Cycle begins at node with value: 2
    else:
        print("No cycle detected.")

    head_no_cycle = ListNode(1)
    head_no_cycle.next = ListNode(2)

    cycle_node_no_cycle = detectCycle(head_no_cycle)
    if cycle_node_no_cycle:
        print("Cycle begins at node with value:", cycle_node_no_cycle.val)
    else:
        print("No cycle detected.")  # Output: No cycle detected.

# ------------------------------------------------------------------------
# Time Complexity: O(n), where n is the number of nodes in the linked list.
# Space Complexity: O(1)
# Pattern: Two Pointers (Slow and Fast)
# ------------------------------------------------------------------------