from q import *
import pytest

def test_empty():
    queue = Queue()
    assert queue.is_empty() is True
def test_add():
    q = Queue()
    q.add("A")
    assert q.head is not None
def test_size():
    q = Queue()
    q.add("A")
    q.add("B")
    q.add("C")
    assert q.size == 3
def test_pop():
    q = Queue()
    q.add("A")
    q.add("B")
    q.add("C")
    pop = q.pop_left()
    assert pop.data == "A"

    
