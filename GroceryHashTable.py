"""Custom hash table using separate chaining for collisions."""

class GroceryHashTable:
    def __init__(self, capacity=11):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be positive.")
        self.buckets = [[] for _ in range(capacity)]
        self.count = 0

    def _index(self, item_id):
        return item_id % len(self.buckets)

    def insert(self, item):
        bucket = self.buckets[self._index(item.item_id)]
        for previous in bucket:
            if previous.item_id == item.item_id:
                raise ValueError("Duplicate grocery item ID.")
        bucket.append(item)
        self.count += 1
        if self.count / len(self.buckets) > 0.75:
            self._resize(len(self.buckets) * 2 + 1)

    def _resize(self, size):
        entries = list(self.values())
        self.buckets = [[] for _ in range(size)]
        self.count = 0
        for item in entries:
            self.buckets[self._index(item.item_id)].append(item)
            self.count += 1

    def get(self, item_id):
        for item in self.buckets[self._index(item_id)]:
            if item.item_id == item_id:
                return item
        return None

    def remove(self, item_id):
        bucket = self.buckets[self._index(item_id)]
        for i, item in enumerate(bucket):
            if item.item_id == item_id:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def values(self):
        for bucket in self.buckets:
            for item in bucket:
                yield item

    def __len__(self):
        return self.count
