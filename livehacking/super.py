class Base1:
    def foo(self):
        print('Base1.foo')

class Base2:
    def foo(self):
        print('Base2.foo')

class A(Base1):
    def foo(self):
        print('A.foo')
        super().foo()
    
class B(Base2):
    def foo(self):
        print('B.foo')
        super().foo()

class D(A, B):
    def foo(self):
        print('D.foo')
        super().foo()


d = D()
d.foo()
