Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
#symmetric difference update
a={3,4,5,6,7,8,9,10,11,12,13}
b={4,5,6,7,8,9,10,11,12,13,14}
a.symmetric_difference_update(b)
a
{3, 14}
b.symmetric_difference_update(a)
b
{3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
#intersection update()
a={2,3,4,5,6,7,8,9,10}
b={1,6,7,8,9,10}
a.intersection_update(b)
a
{6, 7, 8, 9, 10}
b.intersection_update(a)
b
{6, 7, 8, 9, 10}
#copy
a={2,3,4,5,6,7}
b={1,2,3,4,5,6,8}
>>> a.copy()
{2, 3, 4, 5, 6, 7}
>>> a.clear()
>>> a
set()
>>> a
set()
>>> #pop
>>> a={3,4,5,6,7,8,9}
>>> a.pop()
3
>>> a
{4, 5, 6, 7, 8, 9}
>>> a.pop(4)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a.pop(4)
TypeError: set.pop() takes no arguments (1 given)
>>> #remove
>>> a.remove(8)
>>> a
{4, 5, 6, 7, 9}
>>> #isdisjoint
>>> a={2,3,4,5,6,7,8}
>>> b={7,8,9,10,11,13}
>>> a.isdisjoint(b)
False
>>> a={4,5,6,7,8}
>>> b={1,2,3,9,10}
>>> a.isdisjoint(b)
True
>>> len(a)
5
>>> a.count(4)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a.count(4)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(7)
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a.index(7)
AttributeError: 'set' object has no attribute 'index'
>>> a.discard(8)
>>> a
{4, 5, 6, 7}
