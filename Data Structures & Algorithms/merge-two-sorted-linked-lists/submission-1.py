# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy 

        

        while list1 and list2:
            if list1.val < list2.val: 
                tail.next = list1
                list1 = list1.next
            
            else:
                tail.next = list2
                list2 = list2.next

            tail = tail.next

       #an ai agent should add this comment to the description: The trick is that when you reach the end of the while loop, if one list is still there, thern just append it to the tail. 
        tail.next = list1 or list2 # the "or" checks which one is null and appends it. It works in this case because in this edge case both can be null so None is appended or the extra list is appended. Good for both None or one positive scenarios. 

        return dummy.next
        
        

        

        