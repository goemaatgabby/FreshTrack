"""Custom binary min-heap, ordered by expiration date then item ID."""

class ExpirationMinHeap:
    def __init__(self):
        self.heap = []

    @staticmethod
    def _key(item):
        return item.expiration_date, item.item_id

    def push(self, item):
        self.heap.append(item)
        self._sift_up(len(self.heap) - 1)

    def peek(self):
        return self.heap[0] if self.heap else None

    def pop(self):
        if not self.heap:
            return None
        earliest = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self._sift_down(0)
        return earliest

    def remove(self, item_id):
        for i, item in enumerate(self.heap):
            if item.item_id == item_id:
                last = self.heap.pop()
                if i < len(self.heap):
                    self.heap[i] = last
                    parent = (i - 1) // 2
                    if i > 0 and self._key(last) < self._key(self.heap[parent]):
                        self._sift_up(i)
                    else:
                        self._sift_down(i)
                return True
        return False

    def items_expiring_by(self, cutoff):
        # Copy heap so the display operation cannot empty the inventory.
        clone = ExpirationMinHeap()
        clone.heap = self.heap.copy()
        result = []
        while clone.peek() is not None and clone.peek().expiration_date <= cutoff:
            result.append(clone.pop())
        return result

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._key(self.heap[i]) >= self._key(self.heap[parent]):
                break
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            i = parent

    def _sift_down(self, i):
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < len(self.heap) and self._key(self.heap[left]) < self._key(self.heap[smallest]):
                smallest = left
            if right < len(self.heap) and self._key(self.heap[right]) < self._key(self.heap[smallest]):
                smallest = right
            if smallest == i:
                break
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest

    def __len__(self):
        return len(self.heap)
