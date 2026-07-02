class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
    
class LList:
    def __init__(self):
        self.root_node=None
    def insert_rootnode(self,data):
        current_node=Node(data)
        if self.root_node is None:
            self.root_node=current_node
        else:
            current_node.next=self.root_node
            self.root_node=current_node
    def print_list(self):
        current_node=self.root_node
        while current_node is not None:
            print(current_node.data)
            current_node=current_node.next
my_list=LList()
my_list.insert_rootnode(100)
my_list.print_list()

