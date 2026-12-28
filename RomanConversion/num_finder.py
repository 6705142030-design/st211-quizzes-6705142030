class NumFinder:
    def __init__(self):
        self.smallest = float("inf")
        self.largest = float("-inf")

    def find(self, nums):
        """Find the smallest and largest numbers in a non-empty sequence."""
        if not nums:
            raise ValueError("Input list cannot be empty")

        self.smallest = float("inf")
        self.largest = float("-inf")

        for n in nums:
            if n < self.smallest:
                self.smallest = n
            if n > self.largest:
                self.largest = n