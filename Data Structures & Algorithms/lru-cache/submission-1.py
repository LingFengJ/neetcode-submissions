class Node:
    def __init__(self, key, value, prev=None, nex=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.nex = nex

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = dict()
        self.capacity = capacity
        self.length = 0
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.nex = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        ret = 0
        if key not in self.cache:
            ret = -1
        if ret != -1:
            node = self.cache[key]
            self.remove(node)
            self.cache[key] = node
            self.appendList(node)
        return -1 if ret == -1 else self.cache[key].value

    def appendList(self, node):
        curr_last = self.tail.prev
        node.prev = curr_last
        curr_last.nex = node
        node.nex = self.tail
        self.tail.prev = node

    def remove(self, node):
        predecessor = node.prev
        successor = node.nex
        predecessor.nex = successor
        successor.prev = predecessor

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            self.length -= 1

        self.cache[key] = Node(key, value)
        self.appendList(self.cache[key])
        self.length += 1 

        if self.length > self.capacity:
            # remove
            key_to_remove = self.head.nex.key
            del self.cache[key_to_remove]
            self.remove(self.head.nex)
            self.length -= 1
        return 

