# DSA Daily Gym | December | Week 1 | Day 1 | Problem: 430. Flatten a Multilevel Doubly Linked List
# ----------------------------------------------------------------------------------------
# You are given a doubly linked list which in addition to the next and previous pointers,
# it could have a child pointer, which may or may not point to a separate doubly linked list.
# These child lists may have one or more children of their own, and so on, to produce a multilevel data structure,
# Flatten the list so that all the nodes appear in a single-level, doubly linked list.
# You are given the head of the first level of the list.
# Constraints:
# The number of Nodes will not exceed 1000.
# 1 <= Node.val <= 10^5
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        self.child = None

def flatten(head):
    if head is None:
        return None

    current = head

    while current:
        if current.child:
            next_node = current.next
            child_head = current.child

            child_tail = flatten(child_head)

            current.next = child_head
            child_head.prev = current
            current.child = None

            if next_node:
                child_tail.next = next_node
                next_node.prev = child_tail

        current = current.next

    return head

if __name__ == "__main__":
    # Testcase

    head = Node(1)
    head.next = Node(2)
    head.next.prev = head
    head.next.next = Node(3)
    head.next.next.prev = head.next
    head.next.next.next = Node(4)
    head.next.next.next.prev = head.next.next


    head.child = Node(5)
    head.child.prev = None
    head.child.child = Node(6)
    head.child.child.prev = None

    head.child.child.child = Node(7)
    head.child.child.child.prev = None

    head.child.child.prev = None
    head.child.child.data = 6

    head.child.data = 5
    head.child.prev = None

    flattened_head = flatten(head)

    current = flattened_head
    while current:
        print(current.data, end=" ")
        current = current.next

# ----------------------------------------------------------------------------------------
# Time Complexity: O(n)
# Space Complexity: O(1)
# Pattern: Depth First Search (DFS)
# ----------------------------------------------------------------------------------------