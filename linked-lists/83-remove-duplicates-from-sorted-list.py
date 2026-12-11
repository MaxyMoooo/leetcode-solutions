"""
LeetCode 83: Remove Duplicates from Sorted List
Difficulty: Easy
Topic: Linked Lists

Approach:
Use a current pointer to traverse the linked list.
Compare each node's value with the next node's value.
If they are equal, skip the duplicate node by updating
the current node's next reference. Otherwise, move the
current pointer forward.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:

        # Handle an empty linked list
        if head is None:
            return None

        # Track the current node
        current = head

        # Traverse while another node exists
        while current.next is not None:

            # Remove the next node if it is a duplicate
            if current.val == current.next.val:
                current.next = current.next.next

            # Otherwise, move to the next node
            else:
                current = current.next

        # Return the modified linked list
        return head
