# DSA Daily Gym | December | Week 1 | Day 5 | Problem: 21. Merge Two Sorted Lists
# ----------------------------------------------------------------------------------------
# Merge two sorted linked lists and return it as a new sorted list. The new list should be made by splicing together the nodes of the first two lists.
# Constraints:
# The number of nodes in both lists is in the range [0, 50].
# -100 <= Node.val <= 100
# Both l1 and l2 are sorted in non-decreasing order.
# ----------------------------------------------------------------------------------------

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(l1, l2):
    dummy = ListNode()
    current = dummy

    while l1 and l2:
        if l1.val < l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next

    if l1:
        current.next = l1
    elif l2:
        current.next = l2

    return dummy.next

if __name__ == "__main__":
    # Test cases
    l1 = ListNode(1, ListNode(2, ListNode(4)))
    l2 = ListNode(1, ListNode(3, ListNode(4)))
    merged_list = mergeTwoLists(l1, l2)

    current = merged_list
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")

# ------------------------------------------------------------------------
# Time Complexity: O(n + m), where n and m are the lengths of the two linked lists.
# Space Complexity: O(1) (iterative approach)
# Pattern: Two Pointers
# ------------------------------------------------------------------------