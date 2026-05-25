from typing import List, Optional
import math

class ListNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class AdvancedSorter:

    def __init__(self):
        pass

    # =========================================================
    # 1. ARRAY MERGE SORT
    # =========================================================

    def sort_array(self, arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr

        tmp_array = [0] * len(arr)

        self._rec_merge_sort(arr, 0, len(arr) - 1, tmp_array)

        return arr

    def _rec_merge_sort(self, arr, first, last, tmp_array):

        if first >= last:
            return

        mid = (first + last) // 2

        self._rec_merge_sort(arr, first, mid, tmp_array)
        self._rec_merge_sort(arr, mid + 1, last, tmp_array)

        self._merge_virtual(arr, first, mid, last, tmp_array)

    def _merge_virtual(self, arr, left_start, mid, right_end, tmp_array):

        left = left_start
        right = mid + 1
        index = left_start

        while left <= mid and right <= right_end:

            # STABLE
            if arr[left] <= arr[right]:
                tmp_array[index] = arr[left]
                left += 1
            else:
                tmp_array[index] = arr[right]
                right += 1

            index += 1

        while left <= mid:
            tmp_array[index] = arr[left]
            left += 1
            index += 1

        while right <= right_end:
            tmp_array[index] = arr[right]
            right += 1
            index += 1

        for i in range(left_start, right_end + 1):
            arr[i] = tmp_array[i]

    # =========================================================
    # 2. LINKED LIST MERGE SORT
    # =========================================================

    def sort_linked_list(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None or head.next is None:
            return head

        right_head = self._split_linked_list(head)

        left_head = head

        left_sorted = self.sort_linked_list(left_head)
        right_sorted = self.sort_linked_list(right_head)

        return self._merge_linked_lists(left_sorted, right_sorted)

    def _split_linked_list(self, head: ListNode) -> Optional[ListNode]:

        midPoint = head
        curNode = head.next

        while curNode and curNode.next:
            midPoint = midPoint.next
            curNode = curNode.next.next

        right_head = midPoint.next

        midPoint.next = None

        return right_head

    def _merge_linked_lists(
        self,
        listA: Optional[ListNode],
        listB: Optional[ListNode]
    ) -> Optional[ListNode]:

        dummy = ListNode(0)
        tail = dummy

        while listA and listB:

            # STABLE
            if listA.data <= listB.data:
                tail.next = listA
                listA = listA.next
            else:
                tail.next = listB
                listB = listB.next

            tail = tail.next

        tail.next = listA or listB

        return dummy.next

    # =========================================================
    # 3. QUICK SORT PARTITION
    # =========================================================

    def partition_quick(self, arr: List[int], first: int, last: int) -> int:

        mid = (first + last) // 2

        # Median-of-three
        if arr[first] > arr[mid]:
            arr[first], arr[mid] = arr[mid], arr[first]

        if arr[first] > arr[last]:
            arr[first], arr[last] = arr[last], arr[first]

        if arr[mid] > arr[last]:
            arr[mid], arr[last] = arr[last], arr[mid]

        # Pivot ke first
        arr[first], arr[mid] = arr[mid], arr[first]

        pivot = arr[first]

        left = first + 1
        right = last

        done = False

        while not done:

            while left <= right and arr[left] <= pivot:
                left += 1

            while arr[right] > pivot:
                right -= 1

            if left > right:
                done = True
            else:
                arr[left], arr[right] = arr[right], arr[left]

        arr[first], arr[right] = arr[right], arr[first]

        return right

# ==========================
# TESTING NO 2
# LINKED LIST MERGE SORT
# ==========================

# Membuat linked list
head = ListNode(5)
head.next = ListNode(2)
head.next.next = ListNode(8)
head.next.next.next = ListNode(1)
head.next.next.next.next = ListNode(4)

sorter = AdvancedSorter()

# Sorting linked list
sorted_head = sorter.sort_linked_list(head)

# Menampilkan hasil
print("Hasil sorting linked list:")

current = sorted_head
while current:
    print(current.data, end=" -> ")
    current = current.next

print("None")