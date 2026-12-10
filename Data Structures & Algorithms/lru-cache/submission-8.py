from collections import OrderedDict

class Node:
    # Doubly Linked List Node
    def __init__(self, prev = None, next = None, val = 0, key = 0):
        self.prev = prev
        self.next = next
        self.val = val
        self.key = key
        

def remove(node): #remove node between dll
    prev = node.prev
    next = node.next

    prev.next = next
    next.prev = prev

def remove_left(lru): #remove from left
    temp = lru.next.next
    lru.next = temp
    temp.prev = lru

def insert_end(node, mru): #insert at end
    prev = mru.prev
    prev.next, node.next = node, mru
    node.prev, mru.prev = prev, node

class LRUCache:
    #LRU Cache with Hashmap + DLL where get and put is O(1) avg time complexity
    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.lru = Node()
        self.mru = Node()

        self.lru.next = self.mru
        self.mru.prev = self.lru

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        temp = Node(val = self.cache[key].val, key = key)
        remove(self.cache[key])
        insert_end(temp,self.mru)

        self.cache[key] = temp

        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        temp = Node(val = value, key = key)

        if key in self.cache:
            #if the item is present - update val and move to end 
            remove(self.cache[key])    
        insert_end(temp, self.mru)
        self.cache[key] = temp

        if len(self.cache) > self.capacity:
            #remove item from left and del cache as well
            del self.cache[self.lru.next.key]
            remove_left(self.lru)
