# DSA Daily Gym | December | Week 1 | Day 1 | Problem: Merge Sort on Doubly Linked List
# ----------------------------------------------------------------------------------------
# Given the head of a doubly linked list, sort the list using merge sort, and return the sorted list's head.
# The merge sort algorithm is a divide-and-conquer algorithm that divides the input list into two halves, recursively sorts each half, and then merges the two sorted halves back together.
# The merge sort algorithm works in O(n log n) time complexity in the average and worst cases, where n is the number of nodes in the linked list.
# Constraints:
# The number of nodes in the list is in the range [1, 5000].
# -5000 <= Node.val <= 5000
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def merge_sort(head):
    if head is None or head.next is None:
        return head

    second = split(head)

    left = merge_sort(head)
    right = merge_sort(second)

    return merge(left, right)

def split(head):
    slow = head
    fast = head

    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    second = slow.next
    slow.next = None

    if second:
        second.prev = None

    return second

def merge(first, second):
    if not first:
        return second
    if not second:
        return first

    if first.data < second.data:
        first.next = merge(first.next, second)
        first.next.prev = first
        first.prev = None
        return first
    else:
        second.next = merge(first, second.next)
        second.next.prev = second
        second.prev = None
        return second

if __name__ == "__main__":
    # Testcase
    head = Node(4)
    head.next = Node(3)
    head.next.prev = head
    head.next.next = Node(1)
    head.next.next.prev = head.next
    head.next.next.next = Node(5)
    head.next.next.next.prev = head.next.next
    head.next.next.next.next = Node(2)
    head.next.next.next.next.prev = head.next.next.next

    sorted_head = merge_sort(head)

    current = sorted_head
    while current:
        print(current.data, end=" ")
        current = current.next          # Output: 1 2 3 4 5

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n log n)
# Space Complexity: O(log n) 
# Pattern: Doubly Linked List - Divide and Conquer
# ----------------------------------------------------------------------------------------