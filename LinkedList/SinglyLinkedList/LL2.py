#Traversal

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


# Define a class for a Node in the linked list
class Node:
    def __init__(self, value=None):
        # Initialize node with a value and next pointer as None
        self.value = value
        self.next = None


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




linkedList.print()