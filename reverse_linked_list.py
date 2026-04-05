class Node:
    def __init__(self,val,next):
        self.val=val
        self.next=next

list =[2,5,6,8,8]

def reverse_linked_list(head : Node):
    prev = None
    curr = head

    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
    