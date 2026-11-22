# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2: # case 1: empty lists
            return None;
        if not list1: # case 2.1: list1 empty
            return list2;
        if not list2: # case 2.2: list2 empty
            return list1;
        result_head = None;
        if list1.val <= list2.val:
            result_head = list1;
            list1 = list1.next;
        else:
            result_head = list2;
            list2 = list2.next;
        current = result_head;    
        while list1 != None and list2 != None:
            if list1.val <= list2.val:
                current.next = list1
                current = list1
                list1 = list1.next
            else:
                current.next = list2
                current = list2
                list2 = list2.next
        if list1 != None: # if one of the lists is done but the other one still has elements
            current.next = list1
        elif list2 != None:
            current.next = list2        
        return result_head;            
            
            
            
            