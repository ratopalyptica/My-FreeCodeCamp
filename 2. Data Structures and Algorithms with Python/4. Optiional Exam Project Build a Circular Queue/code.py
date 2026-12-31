class CircularQueue():
    def __init__(self, capacity, overwrite = False):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
        self.capacity = capacity
        self.overwrite = overwrite
        self.queue = [None for _ in range(capacity)]
        self.read = 0
        self.write = 0
        self.count = 0

    def is_empty(self):
        return self.count == 0
    
    def is_full(self):
        return self.count == self.capacity

    def enqueue(self, item):
        if not self.is_full():
            self.queue[self.write] = item
            self.write = self.get_index(self.write + 1)
            self.count += 1
            return item
        elif self.overwrite == False:
            return None
        elif self.overwrite == True:
            self.queue[self.write] = item
            self.write = self.get_index(self.write + 1)
            self.read = self.get_index(self.read + 1)
            return item
    
    def dequeue(self):
        if self.count == 0:
            return None
        
        if not self.is_empty():
            item = self.queue[self.read]
            self.queue[self.read] = None
            self.read = self.get_index(self.read + 1)
            self.count -= 1
            return item
        
    def peek(self):
        if not self.is_empty():
            return self.queue[self.read]
        return None

    def get_index(self, index):
        return index % self.capacity

queue = CircularQueue(5)
for item in ['a', 'b', 'c']:
    queue.enqueue(item)
print(queue.queue)  # ['a', 'b', 'c', None, None]
print(queue.count)  # 3

for _ in range(3):
    queue.dequeue()
print(queue.queue)  # [None, None, None, None, None]
print(queue.count)  # 0

for item in ['d', 'e', 'f']:
    queue.enqueue(item)
print(queue.queue)  # ['f', None, None, 'd', 'e']
print(queue.read, queue.write)  # 3 1