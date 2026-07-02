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

def deletion(head):
    if head is None:
        return None
    if head.next is None:
        return None
    curr = head
    while curr.next.next:
        curr = curr.next
    curr.next = None
    return head

# Input and execution
l = list(map(int, input("Enter space-separated numbers: ").split()))
head = create_list(l)

print("Original List:")
display_list(head)

head = deletion(head)

print("After deleting last node:")
display_list(head)

