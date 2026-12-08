class uintz(int):
    def __new__(cls, value) -> "uintz":
        if value < 0:
            value = 0
        return int.__new__(cls, value)

    def __add__(self, other) -> "uintz":
        result = int.__add__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __sub__(self, other) -> "uintz":
        result = int.__sub__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __mul__(self, other) -> "uintz":
        result = int.__mul__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __truediv__(self, other) -> "uintz":
        result = int.__truediv__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __floordiv__(self, other) -> "uintz":
        result = int.__floordiv__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __mod__(self, other) -> "uintz":
        result = int.__mod__(self, other)
        if result < 0:
            result = 0
        return uintz(result)

    def __pow__(self, other) -> "uintz":
        result = int.__pow__(self, other)
        if result < 0:
            result = 0
        return uintz(result)