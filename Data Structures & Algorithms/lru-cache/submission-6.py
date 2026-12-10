from collections import OrderedDict

class LRUCache:
    #basic list based lru with o(n) time complexity for both get and put
    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key: int) -> int:
            if key not in self.cache:  #if key is not present return -1
                return -1
            
            self.cache.move_to_end(key)  #move to end first (no need to remove and then insert again)
            return self.cache[key]   #return the actual value 

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
            self.cache[key] = value
        
        elif key not in self.cache: #if key is not present add to the end
            self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
