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



newBST = BSTNode(10)



#insert data
print(insertNode(newBST,9))
print(insertNode(newBST,34))


print(newBST.leftChild.data)
print(newBST.rightChild.data)