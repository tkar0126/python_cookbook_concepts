class Descriptor:
    def __init__(self, name=None, **opts):
        self.name = name
        for k, v in opts.items():
            setattr(self, k, v)

    def __set__(self, instance, value):
        instance.__dict__[self.name] = value


class Typed(Descriptor):
    expected_type = type(None)

    def __set__(self, instance, value):
        if not isinstance(value, self.expected_type):
            raise TypeError("Value does not match the data type")
        super().__set__(instance, value)


class Unsigned(Descriptor):
    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Entered Value should be >= 0")
        super().__set__(instance, value)


class Integer(Typed):
    expected_type = int


class String(Typed):
    expected_type = str


class UnsignedInteger(Integer, Unsigned):
    pass


def check_attributes(**kwargs):
    def decorate(cls):
        for k, v in kwargs.items():
            if isinstance(v, Descriptor):
                v.name = k
                setattr(cls, k, v)
            else:
                setattr(cls, k, v(k))
        return cls

    return decorate


class Point:
    x = UnsignedInteger('x')
    y = Integer('y')

    def __init__(self, x, y):
        self.x = x
        self.y = y


@check_attributes(name=String)
class Employee:
    def __init__(self, name):
        self.name = name


def main():
    p = Point(1, 2)
    p.y = -2
    print(p.x, p.y)

    e = Employee("arthur")
    print(e.name)
    # e.name = 11



if __name__ == '__main__':
    main()
