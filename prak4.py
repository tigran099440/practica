class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_after(self, node, value):
        new_node = Node(value)
        
        if not node:
            if not self.head:
                self.head = new_node
                self.tail = new_node
            else:
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node
            return

        new_node.next = node.next
        new_node.prev = node
        
        if node.next:
            node.next.prev = new_node
        else:
            self.tail = new_node
            
        node.next = new_node

    def delete_node(self, node):
        if not node:
            return

        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next