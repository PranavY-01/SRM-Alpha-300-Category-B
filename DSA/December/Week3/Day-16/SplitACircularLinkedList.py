# DSA Daily Gym | December | Week 3 | Day 16 | Problem: 2674. Split a Circular Linked List
# -------------------------------------------------------------------------------------------
# Given a circular linked list, split it into two halves. If the number of nodes is odd,
# the extra node should go in the first half. Return the heads of the two halves.
# Constraints:
# 0 <= index, val <= 1000
# The number of nodes in the list is not more than 1000.
# -------------------------------------------------------------------------------------------

class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_end(self, data):
        node = Node(data)

        if self.head is None:
            self.head = self.tail = node
            node.next = self.head
        else:
            self.tail.next = node
            self.tail = node
            self.tail.next = self.head

def split_list(head):

    if head is None:
        return None, None

    if head.next == head:
        return head, None

    slow = head
    fast = head

    # Find the midpoint
    while fast.next != head and fast.next.next != head:
        slow = slow.next
        fast = fast.next.next

    # Identify the second half's tail
    if fast.next == head:
        second_tail = fast
    else:
        second_tail = fast.next

    # Identify the second half's head
    second_head = slow.next

    # Close the first circular list
    slow.next = head

    # Close the second circular list
    second_tail.next = second_head

    return head, second_head

if __name__ == "__main__":
    # Test cases
    cll = CircularLinkedList()

    cll.insert_end(1)
    cll.insert_end(2)
    cll.insert_end(3)
    cll.insert_end(4)
    cll.insert_end(5)
    cll.insert_end(6)    

    head1, head2 = split_list(cll.head)

    print("First half:")
    current = head1
    while True:
        print(current.val, end=" ")
        current = current.next
        if current == head1:
            break

    print("\nSecond half:")
    current = head2
    while True:
        print(current.val, end=" ")
        current = current.next
        if current == head2:
            break


# -------------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Circular Linked List - Split a Circular Linked List
# -------------------------------------------------------------------------------------------