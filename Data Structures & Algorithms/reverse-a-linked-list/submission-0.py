# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        arrnode = [head]
        currentnode = head
        
        while currentnode.next:
            arrnode.append(currentnode.next)
            currentnode = currentnode.next

        n = len(arrnode) - 1
        for i in range(n, 0, -1):
            arrnode[i].next = arrnode[i-1]
        arrnode[0].next = None

        return arrnode[n]