"""
LeetCode 21: Merge Two Sorted Lists
Difficulty: Easy
Topic: Linked Lists

Approach:
Use a dummy node and a tail pointer to build the merged
list. Compare the current nodes of both lists and attach
the smaller node. Once one list is exhausted, attach the
remaining nodes from the other list.

Time Complexity: O(n + m)
Space Complexity: O(1)
"""

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # Create a dummy node to act as the starting point
        dummy = ListNode()

        # Track the last node in the merged list
        tail = dummy

        # Track the current position in each input list
        current1 = list1
        current2 = list2

        # Compare nodes while both lists have nodes remaining
        while current1 is not None and current2 is not None:

            # Attach the smaller node to the merged list
            if current1.val < current2.val:
                tail.next = current1
                tail = tail.next
                current1 = current1.next

            else:
                tail.next = current2
                tail = tail.next
                current2 = current2.next

        # Attach the remaining nodes from either list
        tail.next = current1 or current2

        # Return the merged list, excluding the dummy node
        return dummy.next
