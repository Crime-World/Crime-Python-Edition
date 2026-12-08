class uintz(int):
    def __new__(cls, value):
        if value < 0:
            value = 0
        return int.__new__(cls, value)

    def __add__(self, other):
        result = int.__add__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __sub__(self, other):
        result = int.__sub__(self, other)
        if result < 0:
            result = 0
        return uintz(result)
