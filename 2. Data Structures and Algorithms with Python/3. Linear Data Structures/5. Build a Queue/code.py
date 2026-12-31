class Queue():
    class Node():
        def __init__(self, element):
            self.element = element
            self.next = None
            self.previous = None

    def __init__(self):
        self._back = None
        self._front = None
        self._size = 0

    def enqueue(self, element):
        node = self.Node(element)

        if self._size == 0:
            self._back = node
            self._front = node
        else:
            front_node = self._front
            node.previous = front_node
            front_node.next = node
            self._front = node
        self._size += 1
        return

    def dequeue(self):
        if self._size == 0:
            return None

        back_node = self._back

        if self._size == 1:
            self._back = None
            self._front = None
        else:
            self._back = back_node.next
            self._back.previous = None
        
        self._size -= 1
        return back_node.element

    def front(self):
        if self._size == 0:
            return None
        else:
            return self._back.element

    def size(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def traverse(self):
        print("traversing queue:")
        arr = []
        current = self._back
        while current.next is not None:
            arr.append(current.element)
            current = current.next
        arr.append(current.element)
        return arr

queue = Queue()
print(queue.size())
queue.enqueue(10)
print("size")
print(queue.size())
print(queue.front())
queue.dequeue()
print(queue.front())
print(queue.size())
queue.enqueue(11)
queue.enqueue(12)
queue.enqueue(13)
queue.enqueue(14)
print(queue.traverse())
print(queue.size())
print(queue.front())
print(queue.traverse())
print(queue.dequeue())
print(queue.dequeue())
print(queue.dequeue())
print(queue.dequeue())
print(queue.dequeue())