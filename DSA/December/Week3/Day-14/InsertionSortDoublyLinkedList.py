# DSA Daily Gym | December | Week 3 | Day 14 | Problem: 1474. Insertion Sort List
# ----------------------------------------------------------------------------------------
# Given the head of a doubly linked list, sort the list using insertion sort, and return the sorted list's head.
# The insertion sort iterates, consuming one input element each repetition and growing a sorted output list
# Each iteration, insertion sort removes one element from the input data, finds the location it belongs within the sorted list and inserts it there.
# The following is a graphical example of the insertion sort algorithm. The partially sorted list (black) initially contains only the first element in the list. One element (green) is removed from the input data and inserted in-place into the sorted list with each iteration.
# The insertion sort algorithm is stable and works in O(n^2) time complexity in the average and worst cases, where n is the number of nodes in the linked list.
# Constraints:
# The number of nodes in the list is in the range [1, 5000].
# -5000 <= Node.val <= 5000
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

def insertionSort(head):
    if not head:
        return head

    sorted_list = None
    current = head

    while current:
        next_node = current.next
        current.prev = current.next = None

        if not sorted_list or current.data < sorted_list.data:
            current.next = sorted_list
            if sorted_list:
                sorted_list.prev = current
            sorted_list = current
        else:
            temp = sorted_list
            while temp.next and temp.next.data < current.data:
                temp = temp.next

            current.next = temp.next
            if temp.next:
                temp.next.prev = current
            temp.next = current
            current.prev = temp

        current = next_node

    return sorted_list

if __name__ == "__main__":
    # Testcase
    # Doubly linked list: 4 <-> 3 <-> 1 <-> 5 <-> 2
    head = Node(4)
    head.next = Node(3)
    head.next.prev = head
    head.next.next = Node(1)
    head.next.next.prev = head.next
    head.next.next.next = Node(5)
    head.next.next.next.prev = head.next.next
    head.next.next.next.next = Node(2)
    head.next.next.next.next.prev = head.next.next.next

    sorted_head = insertionSort(head)

    current = sorted_head
    while current:
        print(current.data, end=" ")
        current = current.next      # Output: 1 2 3 4 5

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n^2) 
# Space Complexity: O(1)
# Pattern: Doubly Linked List - Insertion Sort 
# ----------------------------------------------------------------------------------------