
#implement add node at start function
#implement add node at particular index function
#implement reverse linked list function

# common functions to implement
# insert at specific position?
# check if linked_list is empty or not
# reverse link list
# length of linked list
# delete a node

class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList:

    def __init__(self,head:Node):
        self.head = head
    

    def add_node_at_start(self,value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return

        current_node = self.head

        self.head = new_node
        new_node.next = current_node


    def add_node_at_end(self,value):

        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return

        
        current_node = self.head

        while current_node.next:
            current_node = current_node.next

        current_node.next = new_node

    
    def display(self):
        current_node = self.head

        while current_node:
            print(current_node.value)

            current_node = current_node.next
if __name__ == "__main__":
    node_1 = Node(1)
    # node_2 = Node(2)
    # node_3 = Node(3)

    LL = LinkedList(node_1)


    LL.add_node_at_end(value=2)
    LL.add_node_at_end(value=3)
    LL.add_node_at_start(value=4)
    LL.add_node_at_start(value=5)

    LL.display()