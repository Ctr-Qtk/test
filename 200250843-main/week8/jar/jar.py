class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if self._size + n > self.capacity:
            raise ValueError("Déposer plus de cookie qu'il n'y a de capacité ?")
        self._size += n

    def withdraw(self, n):
        if self._size - n < 0:
            raise ValueError("Tu retires trop de cookie")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
