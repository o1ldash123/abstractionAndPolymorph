from abc import ABC , abstractmethod

class AbClass(ABC) :
    def print(slf,x) :
        print('passed value : ' , x)
    @abstractmethod
    def task(slf) :
        print('we are inside Absclass tasks')
class test_class(AbClass) :
    def task(slf) :
        print('we are inside test class task')
testObj = test_class()
testObj.task()
testObj.print(100)
