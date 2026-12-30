class DoublyLinkedList():
    class Node:
        def __init__(self, element, previous=None):
            self.element = element
            self.previous = previous
            self.next = None
            
    def __init__(self):
        self.length = 0
        self.head = None
        self.tail = None

    def is_empty(self):
        if self.length == 0:
            return True
        return False

    def add(self, element):
        node = self.Node(element, self.tail)
        if self.length == 0:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.length += 1

    def remove(self, element):
        current_node = self.head

        while current_node is not None:
            next_node = current_node.next
            if current_node.element == element:
                if current_node.previous is not None:
                    current_node.previous.next = current_node.next
                else:
                    self.head = current_node.next

                if current_node.next is not None:
                    current_node.next.previous = current_node.previous
                else:
                    self.tail = current_node.previous
                
                self.length -= 1
            current_node = next_node
            

    def reverse(self):
        if self.head is None or self.length == 1:
            return
        
        current = self.head
        new_head = None
        new_tail = self.head

        while current:
            print(current.element)
            temp = current.previous
            current.previous = current.next
            current.next = temp
            new_head = current
            current = current.previous
        
        self.head = new_head
        self.tail = new_tail
        
            

    def to_list(self):
        start = self.head
        next_item = start
        arr = []
        while next_item is not None:
            arr.append(next_item.element)
            next_item = next_item.next
        return arr
            
doubly = DoublyLinkedList()
doubly.add(29)
doubly.add(27)            
doubly.add(25)            
doubly.add(24)            
doubly.add(23)     
print(doubly.to_list())

doubly.remove(25)
print(doubly.to_list())

doubly.reverse()
print("reversing")
print(doubly.to_list())
