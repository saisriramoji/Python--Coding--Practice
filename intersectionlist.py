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

def intersection(head1, head2):
    d=Node(None)
    p=d
    val2=set()
    curr=head2
    while curr: 
        val2.add(curr.val)
        curr=curr.next

        curr=head1

    while curr:
        if curr.val in val2:
            d.next=Node(curr.val)
            d=d.next

        curr=curr.next
    return p.next


l1=list(map(int, input().split()))
head1 = create_list(l1)
display_list(head1)
l2=list(map(int, input().split()))
head1 = create_list(l2)
display_list(head2)
head_i=intersection(head1,head2)