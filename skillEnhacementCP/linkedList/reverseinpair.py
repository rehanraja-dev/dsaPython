
class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None
        

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self,data):
        new_node = Node(data)
        new_node.next = self.head   #type:ignore
        self.head = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data,end='->')
            current = current.next
        print("None")

    def reverseinpair(self):
        prev = None
        current = self.head

        while current and current.next:
            temp = current.next.next #type:ignore
            current.next.next = current #type:ignore
            if prev is None:
                self.head = current.next #type:ignore
            else:
                prev.next = current.next #type:ignore       
        current.next = temp #type:ignore


            

s1 = LinkedList()

s1.insert_at_beginning(10)
s1.insert_at_beginning(20)
s1.insert_at_beginning(30)
s1.insert_at_beginning(40)
s1.insert_at_beginning(50)
s1.insert_at_beginning(60)

s1.print_list()
s1.reverseinpair()
s1.print_list()
