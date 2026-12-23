import sys 

sys.stdin = open('input.txt', 'r')
sys.stdout = open('output.txt', 'w')

class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None 
        self.prev = None
class LinkedList:
    def __init__(self):
        self.head = None 
    
    def insertAtEnd(self, data):
        newNode = Node(data)
        current = self.head 
        if self.head is None:
            self.head = newNode
            return
        while current.next is not None:
            current = current.next 
        current.next = newNode
        newNode.prev = current
        return 
    def insertHead(self, data):
        newNode = Node(data)
        current = self.head 
        current.prev= newNode
        newNode.next = current
        self.head = newNode
        return
    def print(self):
        current = self.head 
        while current is not None:
            print(current.data, end = " > ")
            current = current.next 
        print()
        return 
    def reverse(self):
        current = self.head 
        while current.next is not None:
            current = current.next
        while current is not None:
            print(current.data, end= " > ")
            
            current = current.prev
        print()
        return

dl = LinkedList()

dl.insertAtEnd(4)
dl.insertAtEnd(3)
dl.insertHead(2)
dl.print()

dl.reverse()
