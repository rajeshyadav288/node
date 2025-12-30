class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def iterate(head):
    temp = head
    while temp:
        print(temp.val, end=" -> ")
        temp = temp.next
    print("None")


def deleteNode(x, head):
    if head is None:
        return None

    # Delete first node
    if x == 1:
        return head.next

    temp = head
    cnt = 1

    while cnt < x - 1 and temp.next:
        temp = temp.next
        cnt += 1

    if temp.next:
        temp.next = temp.next.next

    return head


# Create linked list
head = Node(5)
head.next = Node(8)
head.next.next = Node(6)
head.next.next.next = Node(1)
head.next.next.next.next = Node(4)

# Delete 2nd node
head = deleteNode(2, head)

# Print list
iterate(head)
