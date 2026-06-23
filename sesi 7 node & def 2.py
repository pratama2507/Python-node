class Node:
    def __init__(self, isi):
        self._isi = isi
        self._next = None

class SLL:
    def __init__(self):
        self._head = None

    def add1(self, isi):
        a=Node(isi)
        if self._head == None:
            self._head = a
        else:
            a._next = self._head
            self._head = a

    def cetak(self):
        a=self._head
        while a != None:
            print(a._isi)
            a=a._next

mySLL = SLL()
mySLL.add1("a")
mySLL.add1("b")
mySLL.cetak()