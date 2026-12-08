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

    def __mul__(self, other):
        result = int.__mul__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __truediv__(self, other):
        result = int.__truediv__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __floordiv__(self, other):
        result = int.__floordiv__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __mod__(self, other):
        result = int.__mod__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __pow__(self, other):
        result = int.__pow__(self, other)
        if result < 0:
            result = 0
        return uintz(result)