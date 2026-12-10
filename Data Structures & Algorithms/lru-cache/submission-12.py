class Node:
    __slots__ = ['prev', 'next', 'val', 'key']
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
        
        node = self.cache[key]
        remove(node)
        insert_end(node,self.mru)

        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            #if the item is present - update val and move to end 
            node = self.cache[key]
            node.val = value
            remove(node) 
            insert_end(node, self.mru)
            return
        
        temp = Node(val = value, key = key)   
        insert_end(temp, self.mru)
        self.cache[key] = temp

        if len(self.cache) > self.capacity:
            oldest = self.lru.next
            #remove item from left and del cache as well
            del self.cache[oldest.key]
            remove(oldest)
