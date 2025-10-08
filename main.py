class BubbleSorter:
    def __init__(self, nums):
        self.nums = nums

    def display(self):
        print(f"Current data: {self.nums}")

    def sort(self):
        for i in range(len(self.nums)):
            for j in range(len(self.nums)-1):
                if self.nums[j] > self.nums[j + 1]:
                    self.nums[j], self.nums[j + 1] = self.nums[j + 1], self.nums[j]
            print(f"After round {i+1}:{self.nums}")


if __name__ == "__main__":
    num = [64, 34, 25, 12, 22, 11, 90]
    sorter = BubbleSorter(num)

    print("Before sorting:")
    sorter.display()

    sorter.sort()

    print("After sorting:")
    sorter.display()