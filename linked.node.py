class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def create_list(l):
    head = Node(l[0])
    curr = head
    for i in l[1:]:
        curr.next = Node(i)
        curr = curr.next
    return head

def display_list(head):
    curr = head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next
    print("None")

l = list(map(int, input("Enter space-separated numbers: ").split()))
head = create_list(l)
display_list(head)
