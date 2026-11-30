# DSA Daily Gym | November | Week 3 | Day 30 | Problem: 234. Palindrome Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a singly linked list, return true if it is a palindrome or false otherwise.
# Constraints:
# The number of nodes in the list is in the range [1, 10^5].
# 0 <= Node.val <= 9
# ----------------------------------------------------------------------------------------

# Defining the ListNode class
class ListNode:               
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Main function
def reverseList(head):
    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

def isPalindrome(head):
    if head is None or head.next is None:
        return True

    slow = head
    fast = head

    # Find middle
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # Reverse second half
    second_half = reverseList(slow.next)

    first = head
    second = second_half

    result = True

    # Compare both halves
    while second:
        if first.val != second.val:
            result = False
            break

        first = first.next
        second = second.next

    # Restore original list
    slow.next = reverseList(second_half)

    return result


def buildList(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next

if __name__ == "__main__":
    # Example usage
    values = [1, 2, 2, 1]
    head = buildList(values)
    print(isPalindrome(head))  # Output: True

    values = [1, 2]
    head = buildList(values)
    print(isPalindrome(head))  # Output: False

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Two Pointers - Linked List
# ----------------------------------------------------------------------------------------