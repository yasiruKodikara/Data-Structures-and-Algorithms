#Deletion
# Define a class for a Node in the linked list
class Node:
    def __init__(self, value=None):
        # Initialize node with a value and next pointer as None
        self.value = value
        self.next = None

# Define a class for Singly Linked List (SLL)
class sll:
    def __init__(self):
        # Initialize head and tail of the linked list as None
        self.head = None
        self.tail = None

    # Make the linked list iterable (so we can use 'for node in linkedList')
    def __iter__(self):
        node = self.head
        # Yield each node one by one until the end of the list
        while node:
            yield node
            node = node.next

    def print(self):
        if self.head is None:
            print("The linked list is empty.")
        else:
            node = self.head
            while node is not None:
                print(node.value, end=" -> ")
                node = node.next
            print()

    # Insert a new node with value 6 at the end of the linked list
    def insert(self,value,location):
        newNode = Node(value)
        if self.head is None:
            self.head = newNode
            self.tail = newNode
        else:
            if location == 0:
                newNode.next = self.head
                self.head = newNode
            elif location == -1:
                self.tail.next = newNode
                self.tail = newNode
            else:
                tempNode = self.head
                index = 0
                while index < location-1 and tempNode.next is not None :
                    tempNode = tempNode.next
                    index += 1
                nextNode = tempNode.next
                tempNode.next = newNode
                newNode.next = nextNode

    def search(self,value):
        if self.head is None:
            print("The linked list is empty.")
        else:
            node = self.head
            while node is not None:
                if node.value == value:
                    print(f"Value {value} found in the linked list.")
                    return
                node = node.next
            print(f"Value {value} not found in the linked list.")

    # Deletion
    def delete(self,location):
        if location==0:
            if self.head.next == self.tail.next:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
        elif location == -1:
            if self.head.next == self.tail.next:
                self.head = None
                self.tail = None
            else:
                node = self.head
                while node is not None:
                    if node.next == self.tail:
                        break
                    node = node.next
                node.next = None
                self.tail = node
        else:
            tempNode = self.head
            index = 0
            while index < location-1 and tempNode.next is not None:
                tempNode = tempNode.next
                index += 1
            nextNode = tempNode.next
            tempNode.next = nextNode.next
# Create an instance of the singly linked list
linkedList = sll()

# Create two nodes with values 4 and 5
node1 = Node(4)
node2 = Node(5)
node3 = Node(6)

# Set the head of the linked list to node1
linkedList.head = node1

# Link node1 to node2
node1.next = node2

node2.next = node3

# Set the tail of the linked list to node2
linkedList.tail = node2



linkedList.insert(6,0)
linkedList.insert(800000,-1)
linkedList.insert(400000,2)

linkedList.print()

linkedList.search(6)
linkedList.search(890)

linkedList.delete(2)

linkedList.print()