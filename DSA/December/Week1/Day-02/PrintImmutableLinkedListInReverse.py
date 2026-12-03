# DSA Daily Gym | December | Week 1 | Day 2 | Problem: 1265. Print Immutable Linked List in Reverse
# ----------------------------------------------------------------------------------------
# Given an ImmutableLinkedList, print out all values of each node in reverse with the help of the following functions:
# ImmutableListNode.printValue(): Print the value of the current node.
# ImmutableListNode.getNext(): Return the next node.
# You must solve this problem without modifying the linked list.
# Constraints:
# The number of nodes in the linked list is in the range [1, 1000].
# ----------------------------------------------------------------------------------------

class ImmutableListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

    def printValue(self):
        print(self.val)

    def getNext(self):
        return self.next

def printLinkedListInReverse(head):
    if head is None:
        return

    # Recursive call to the next node
    printLinkedListInReverse(head.getNext())

    # Print the value of the current node after returning from recursion
    head.printValue()

if __name__ == "__main__":
    # Test cases
    # Create an immutable linked list: 1 -> 2 -> 3 -> 4 -> 5
    head = ImmutableListNode(1)
    head.next = ImmutableListNode(2)
    head.next.next = ImmutableListNode(3)
    head.next.next.next = ImmutableListNode(4)
    head.next.next.next.next = ImmutableListNode(5)

    # Print the linked list in reverse
    print("Linked list in reverse:")
    printLinkedListInReverse(head)  # Output: 5 4 3 2 1