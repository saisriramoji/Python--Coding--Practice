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
    print()

def swap(head):
    curr=head
    while curr and curr.next:
        curr.val,curr.next.val=curr.next.val,curr.val
        curr=curr.next.next
    return head

l = list(map(int, input("Enter space-separated numbers: ").split()))
head = create_list(l)
display_list(head)
head=swap(head)
display_list(head)