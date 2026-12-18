class ListNode:
    def __init__(self, val, prev = None, next = None):
        self.prev = prev
        self.val = val
        self.next = next
class MyLinkedList:

    def __init__(self): # DONE
        self.head = None
        self.tail = None
        self.number_of_elements = 0;

    def get(self, index: int) -> int: # DONE
        if index < 0 or index >= self.number_of_elements: # index negative or larger than list size
            return -1
        current = self.head;
        counter = 0;
        while counter < index:
            current = current.next
            counter += 1;
        return current.val;            
        

    def addAtHead(self, val: int) -> None: # DONE
        if self.head == None: # empty list
            new_head = ListNode(val, None, None);
            self.head = new_head;
            self.tail = new_head
            self.number_of_elements += 1
            return;
        new_head = ListNode(val, None, self.head)
        self.head.prev = new_head
        self.head = new_head;
        self.number_of_elements += 1
        

    def addAtTail(self, val: int) -> None: # DONE
        if self.tail == None: # empty list
            new_tail = ListNode(val, None, None);
            self.head = new_tail;
            self.tail = new_tail;
            self.number_of_elements += 1;
            return;
        new_tail = ListNode(val, self.tail, None)
        self.tail.next = new_tail
        self.tail = new_tail    
        self.number_of_elements += 1
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index == 0:
            self.addAtHead(val)
            return
        if index == self.number_of_elements:
            self.addAtTail(val)
            return  
        if index > self.number_of_elements:
            return
        current = self.head
        counter = 0;
        while counter < index - 1: # index = 2 1->2->3->4, iterate till index 2
            counter += 1
            current = current.next
        to_be_shifted = current.next
        new_node = ListNode(val, current, to_be_shifted)
        to_be_shifted.prev = new_node
        current.next = new_node
        self.number_of_elements += 1;    
            
        
    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.number_of_elements: # index negative or larger than list size
            return -1
        if self.number_of_elements == 0: # empty list
            self.head = None;
            self.tail = None;
            return;
        if index == 0: # delete at head
            if self.number_of_elements == 1:
                self.head = None
                self.tail = None
                self.number_of_elements = 0
                return
            self.head.next.prev = None
            self.head = self.head.next;
            self.number_of_elements -= 1;
            return;
        if index == self.number_of_elements - 1: # delete at tail
            self.tail.prev.next = None
            self.tail = self.tail.prev;
            self.number_of_elements -= 1;
            return;    
        iterator = 0;
        current_node = self.head
        while iterator != index:
            iterator += 1;
            current_node = current_node.next;    
        current_node.prev.next = current_node.next;
        current_node.next.prev = current_node.prev;
        self.number_of_elements -= 1;    
        return;
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)