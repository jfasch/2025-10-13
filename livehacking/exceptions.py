(Dies, Das, Sonstnochwas) = range(1,4)

class MyOwnException(Exception):
    def __init__(self, msg, errorcode):
        super().__init__(msg)
        self.errorcode = errorcode
    def __str__(self):
        return f'{super().__str__()} ({self.errorcode})'
        # str(super())???

class SpecificException1(MyOwnException):
    pass
class SpecificException2(MyOwnException):
    pass

def f():
    raise SpecificException2('shit happened', Sonstnochwas)

try:
    f()
except MyOwnException as e:
    print('nix', e)

e = Exception('xxx')
print(str(e))
