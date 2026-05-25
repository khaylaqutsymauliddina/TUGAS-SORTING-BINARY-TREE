from typing import List, Optional
from collections import deque


class ExprHeapSorter:

    def __init__(self, expr_str: str):
        self.expr = expr_str
        self.values = []

    def parse_and_evaluate(self) -> List[int]:

        tokens = deque(self.expr.replace(" ", ""))

        root = self._build_tree(tokens)

        self.values = self._eval_tree(root)

        return self.values

    def _build_tree(self, tokens: deque) -> Optional[dict]:

        if not tokens:
            return None

        token = tokens.popleft()

        if token == '(':

            left = self._build_tree(tokens)

            operator = tokens.popleft()

            right = self._build_tree(tokens)

            tokens.popleft()  # buang ')'

            return {
                'val': operator,
                'left': left,
                'right': right
            }

        else:
            return {
                'val': int(token),
                'left': None,
                'right': None
            }

    def _eval_tree(self, node: Optional[dict]) -> List[int]:

        if node is None:
            return []

        if node['left'] is None and node['right'] is None:
            return [node['val']]

        left_vals = self._eval_tree(node['left'])
        right_vals = self._eval_tree(node['right'])

        left = left_vals[-1]
        right = right_vals[-1]

        op = node['val']

        if op == '+':
            result = left + right
        elif op == '-':
            result = left - right
        elif op == '*':
            result = left * right
        elif op == '/':

            if right == 0:
                raise ValueError("Division by zero")

            result = left // right
        else:
            raise ValueError("Invalid operator")

        return left_vals + right_vals + [result]

    def heapsort_inplace(self, arr: List[int]) -> List[int]:

        n = len(arr)

        if n <= 1:
            return arr

        # Build max heap
        for i in range(n // 2 - 1, -1, -1):
            self._sift_down(arr, n, i)

        # Sorting
        for end in range(n - 1, 0, -1):

            arr[0], arr[end] = arr[end], arr[0]

            self._sift_down(arr, end, 0)

        return arr

    def _sift_down(self, arr: List[int], heap_size: int, idx: int):

        while True:

            largest = idx

            left = 2 * idx + 1
            right = 2 * idx + 2

            if left < heap_size and arr[left] > arr[largest]:
                largest = left

            if right < heap_size and arr[right] > arr[largest]:
                largest = right

            if largest == idx:
                break

            arr[idx], arr[largest] = arr[largest], arr[idx]

            idx = largest

    def is_complete_tree(self, arr: List[int]) -> bool:

        n = len(arr)

        for i in range(n):

            left = 2 * i + 1
            right = 2 * i + 2

            if left < n and left >= n:
                return False

            if right < n and right >= n:
                return False

        return True
    
# ==========================
# TESTING NO 4
# EXPR HEAPSORTER
# ==========================

expr = "((8*5)+(9/(7-4)))"

obj = ExprHeapSorter(expr)

# Parse dan evaluasi expression tree
hasil = obj.parse_and_evaluate()

print("Hasil evaluasi tree:", hasil)

# Heap sort
arr = [7, 2, 9, 1, 5]

print("Array sebelum sorting:", arr)

sorted_arr = obj.heapsort_inplace(arr)

print("Array setelah heapsort:", sorted_arr)

# Cek complete tree
print("Apakah complete tree?", obj.is_complete_tree(arr))