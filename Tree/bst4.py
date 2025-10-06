class BSTNode:
    def __init__(self,data):
        self.data = data
        self.leftChild = None
        self.rightChild = None

def insertNode(rootNode,nodeValue):
    if rootNode.data == None:
        rootNode.data = nodeValue
    elif nodeValue <= rootNode.data:
        if rootNode.leftChild == None:
            rootNode.leftChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.leftChild,nodeValue)

    else:
        
        if rootNode.rightChild == None:
            rootNode.rightChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightChild,nodeValue)
    return f'{nodeValue} is inserted' 

#Traversal

#Preorder Traversal
def preOrderTraversal(rootNode):
    if not rootNode:
        return 'there is no tree'
    else:
        print(rootNode.data,end=" ")
        preOrderTraversal(rootNode.leftChild)
        preOrderTraversal(rootNode.rightChild)

#Inorder Traversal
def inOrderTraversal(rootNode):
    if not rootNode:
        return 'there is no tree'
    else:
        inOrderTraversal(rootNode.leftChild)
        print(rootNode.data,end=" ")
        inOrderTraversal(rootNode.rightChild)



#Postorder Traversal
def postOrderTraversal(rootNode):
    if not rootNode:
        return 'there is no tree'
    else:
        postOrderTraversal(rootNode.leftChild)
        postOrderTraversal(rootNode.rightChild)
        print(rootNode.data,end=" ")

#search
def searchNode(rootNode,nodeValue):
    if rootNode.data == nodeValue:
        print('found')
    elif nodeValue < rootNode.data:
        if rootNode.leftChild is not None:
            if rootNode.leftChild == nodeValue:
                print('found')
            else:
                searchNode(rootNode.leftChild,nodeValue)
        else:
            print('not found')

    else:
        if rootNode.rightChild is not None:
            if rootNode.rightChild == nodeValue:
                print('found')
            else:
                searchNode(rootNode.rightChild,nodeValue)
        else:
            print('not found')


def minValNode(bstNode):
    current = bstNode
    while (current.leftChild is not None):
        current = current.leftChild
    return current

#Delete
def deleteNode(rootNode,nodeValue):
    if rootNode is None:
        return rootNode
    if nodeValue < rootNode.data:
        rootNode.leftChild = deleteNode(rootNode.leftChild,nodeValue)
    elif nodeValue > rootNode.data:
        rootNode.rightChild = deleteNode(rootNode.rightChild,nodeValue)
    else:
        if rootNode.leftChild is None:
            temp = rootNode.rightChild
            rootNode = None
            return temp
        if rootNode.rightChild is None:
                temp = rootNode.leftChild
                rootNode = None
                return temp
        temp = minValNode(rootNode.rightChild)
        rootNode.data = temp.data
        rootNode.rightChild = deleteNode(rootNode.rightChild,temp.data)
    return rootNode



newBST = BSTNode(6)



#insert data

insertNode(newBST,4)
insertNode(newBST,8)
insertNode(newBST,2)
insertNode(newBST,5)
insertNode(newBST,9)
insertNode(newBST,1)

#Traversal testings

preOrderTraversal(newBST)
print()
inOrderTraversal(newBST)
print()
postOrderTraversal(newBST)
print()

#search
searchNode(newBST,9)
searchNode(newBST,92)

#delete
preOrderTraversal(newBST)
print()
deleteNode(newBST,1)
print()
preOrderTraversal(newBST)