import random
class Node:
    def __init__(self, initdata):
        self.data = initdata
        self.next = None
        
class Queue:
    def __init__(self):
        self.head = None
        self.size = 0
        
    def __str__(self):
        print(f"First name: " + {self.first} + "Last name: " + {self.last}
              + "Student Id: " + {self.sid})

    def add(self, item):
        new_node = Node(item)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                if current.next is None:
                    break
                current = current.next
            current.next = new_node
        self.size += 1
        
    def pop_left(self):
        if not self.head:
            return None
        current_head = self.head
        self.head = self.head.next
        self.size -= 1
        return current_head
    
    def is_empty(self):
        if self.head: return False
        return True

    def __iter__(self):
        node = self.head
        while node:
            yield node
            node = node.next

    def __repr__(self):
        return_str = "Queue object: "
        for node in self:
            return_str += str(node.data)
        return return_str
    def __str__(self):
        return_str = "Queue object: "
        for node in self:
            return_str += str(node.data)
        return return_str
    
class Students:
    def __init__(self, first, last, sid):
        self.first = first
        self.last = last
        self.sid = random.randint(1000,9999)
    def __str__(self):
        return f"{self.first} {self.last} (ID: {self.sid})"
    def __repr__(self):
        return self.__str__()

if __name__ == '__main__' :

    student1 = Students(first = "Munashe", last = "Gwashavanhu", sid = random.randint(1000,9999)) 
    student2 = Students(first = "Daniel", last = "Alvarez", sid = random.randint(1000,9999))
    student3 = Students(first = "Marcus", last = "Aurelius", sid = random.randint(1000,9999))

   
    waitlist = Queue()

    waitlist.add(student1)
    waitlist.add(student2)
    waitlist.add(student3)

    print(waitlist)

    while waitlist.size > 0:
        waitlist.pop_left()
        print(waitlist)
