# DSA Daily Gym | December | Week 2 | Day 12 | Problem: 146. LRU Cache
# ----------------------------------------------------------------------------------------
# Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.
# Implement the LRUCache class:
# - LRUCache(int capacity) Initialize the LRU cache with positive size capacity.
# - int get(int key) Return the value of the key if the key exists, otherwise return -1.
# - void put(int key, int value) Update the value of the key if the key exists.
#   Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.
# Constraints:
# 1. 1 <= capacity <= 3000
# 2. 0 <= key <= 10^4
# 3. 0 <= value <= 10^5
# 4. At most 2 * 10^5 calls will be made to get and put.
# ----------------------------------------------------------------------------------------

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    def insert_front(self, node):
        first = self.head.next

        node.prev = self.head
        node.next = first

        self.head.next = node
        first.prev = node

    def get(self, key):
        if key not in self.cache:
            return -1

        node = self.cache[key]

        self.remove(node)
        self.insert_front(node)

        return node.value

    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self.remove(node)
            self.insert_front(node)

        else:
            node = Node(key, value)

            self.cache[key] = node
            self.insert_front(node)

            if len(self.cache) > self.capacity:
                lru = self.tail.prev
                self.remove(lru)
                del self.cache[lru.key]

if __name__ == "__main__":
    # Testcase
    lru_cache = LRUCache(2)

    lru_cache.put(1, 1)
    lru_cache.put(2, 2)
    print(lru_cache.get(1))  # returns 1

    lru_cache.put(3, 3)      # evicts key 2
    print(lru_cache.get(2))  # returns -1 (not found)

    lru_cache.put(4, 4)      # evicts key 1
    print(lru_cache.get(1))  # returns -1 (not found)
    print(lru_cache.get(3))  # returns 3
    print(lru_cache.get(4))  # returns 4

# ----------------------------------------------------------------------------------------
# Time Complexity: O(1) for both get and put operations
# Space Complexity: O(capacity)
# Pattern: Doubly Linked List + Hash Map
# ----------------------------------------------------------------------------------------