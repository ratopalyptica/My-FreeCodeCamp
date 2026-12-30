class LinkedList:
    class Node:
        def __init__(self, element):
            self.element = element
            self.next = None

    def __init__(self):
        self.length = 0
        self.head = None

    def is_empty(self):
        return self.length == 0

    def add(self, element):
        node = self.Node(element)
        if self.is_empty():
            self.head = node
        else:
            current_node = self.head
            while current_node.next is not None:
                current_node = current_node.next
            current_node.next = node
        self.length += 1

    def remove(self, element):
        previous_node = None
        current_node = self.head
        while current_node is not None and current_node.element != element:
            previous_node = current_node
            current_node = current_node.next
        if current_node is None:
            return
        elif previous_node is not None:
            previous_node.next = current_node.next
        else:
            self.head = current_node.next
        self.length -= 1

    def contains(self, value):
        current_element = self.head
        if self.length == 0:
            return False
        if current_element.element == value:
            return True
        while current_element.next is not None:
            if current_element.element == value:
                return True
            else:
                current_element = current_element.next
        if current_element.element == value:
            return True
        return False

    def get_at(self, index):
        element = None
        if not isinstance(index, int) or self.length <= index or index < 0 or self.length == 0:
            return None
        else:
            element = self.head
            counter = 0
            while counter != index:
                element = element.next
                counter += 1
            return element.element

    def insert_at(self, index, value):
        element = None
        element_previous = None
        if self.length == 0:
            node = self.Node(value)
            self.head = node
            self.length += 1
            return True
        elif index == 0:
            next_element = self.head
            node = self.Node(value)
            self.head = node
            node.next = next_element
            self.length += 1
            return True
        elif self.length < index or index < 0:
            return False
        else:
            node = self.Node(value)
            element = self.head
            counter = 0

            while counter != index:
                element_previous = element
                element = element.next
                counter += 1

            element_previous.next = node
            node.next = element
            self.length += 1
            return True

    def remove_at(self, index):
        element = None
        element_previous = None
        if self.length <= index or index < 0:
            return False
        elif index == 0 or self.length == 1:
            element = self.head
            self.head = element.next
            self.length -= 1
            return
        else:
            element = self.head
            counter = 0

            while counter != index:
                element_previous = element
                element = element.next
                counter += 1
            element_previous.next = element.next
            self.length -= 1

    def clear(self):
        self.length = 0
        self.head = None

    def __str__(self):
        output = ""
        element = self.head
        output = "printing linkedlist:\n"
        if self.length == 0:
            output += "Empty linkedlist!\n"
        else:
            element = self.head
            counter = 0
            while element is not None:
                output += f"{element.element}\n"
                element = element.next
                counter += 1
        return output[:-1]

my_list = LinkedList()
my_list.add(2)
my_list.add(3)
my_list.add(4)
my_list.add(5)
my_list.add(6)
my_list.add(7)
print(my_list.contains(2))
print(my_list.get_at(3))
my_list.insert_at(3, 10)
print("getting at 7")
print(my_list.get_at(6))
print("Inserted 10, at position 3")
print(my_list.get_at(3))
print(my_list.get_at(4))
print(my_list)
print("contains")
print(my_list.contains(2))
print(my_list.contains(7))
print("indices")
print(my_list.get_at("kekke"))
my_list.remove_at(0)
print(my_list)
my_list2 = LinkedList()
my_list.clear()
my_list2.add(1)
my_list2.add(2)
my_list2.remove_at(0)
print(my_list2)
my_list2.insert_at(0, 10)
print(my_list2)