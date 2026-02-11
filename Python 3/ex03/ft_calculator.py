class calculator:
    """
    A simple calculator class that applies arithmetic operations
    to a list of numbers using operator overloading.
    """

    def __init__(self, list):
        """
        Initializes the calculator with a list of numbers.

        Args:
            list (list): A list of numeric values to operate on.
        """
        self.nums = []
        for num in list:
            self.nums.append(num)

    def __add__(self, object):
        """
        Adds a number to each element of the list.
        """
        self.nums = list(map(lambda x: x + object, self.nums))
        print(self.nums)

    def __mul__(self, object):
        """
        Multiplies each element of the list by a number.
        """
        self.nums = list(map(lambda x: x * object, self.nums))
        print(self.nums)

    def __sub__(self, object):
        """
        Subtracts a number from each element of the list.
        """
        self.nums = list(map(lambda x: x - object, self.nums))
        print(self.nums)

    def __truediv__(self, object):
        """
        Divides each element of the list by a number.
        """
        try:
            self.nums = list(map(lambda x: x / object, self.nums))
            print(self.nums)
        except ZeroDivisionError:
            print("You can't divide by zero")
