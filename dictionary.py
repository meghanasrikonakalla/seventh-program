Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #dict{}
>>> a={"name":"Meghana","year":2026,"month":3}
>>> print(a)
{'name': 'Meghana', 'year': 2026, 'month': 3}
>>> type(a)
<class 'dict'>
>>> b={"name","year","month"}
>>> print(b)
{'name', 'month', 'year'}
>>> type(b)
<class 'set'>
>>> a.keys()
dict_keys(['name', 'year', 'month'])
>>> a.values()
dict_values(['Meghana', 2026, 3])
>>> a.items()
dict_items([('name', 'Meghana'), ('year', 2026), ('month', 3)])
>>> #update
>>> a={"name":"Meghana","city":"vja","date":31}
>>> a.update({"year":2026})
>>> a
{'name': 'Meghana', 'city': 'vja', 'date': 31, 'year': 2026}
>>> a.update({"month":32},{"time":10})
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.update({"month":32},{"time":10})
TypeError: update expected at most 1 argument, got 2
>>> a.update({"month":32,"time":10})
>>> a
{'name': 'Meghana', 'city': 'vja', 'date': 31, 'year': 2026, 'month': 32, 'time': 10}
>>> #setdefault
>>> a={"mailid":"meghana@gmail.com"}
>>> a.setdefault("name":"Meghana")
SyntaxError: invalid syntax
>>> a.setdefault("name","Meghana")
'Meghana'
>>>  a
...  
SyntaxError: unexpected indent
>>> a
{'mailid': 'meghana@gmail.com', 'name': 'Meghana'}
>>> #pop
>>> a.pop()
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop(name)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a.pop(name)
NameError: name 'name' is not defined
a.pop("name")
'Meghana'
a
{'mailid': 'meghana@gmail.com'}
a.pop("meghana@gmail.com")
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    a.pop("meghana@gmail.com")
KeyError: 'meghana@gmail.com'
#copy
a.copy()
{'mailid': 'meghana@gmail.com'}
#clear
a.clear()
a
{}
b={}
b.update({"day":"tuesday"})
b
{'day': 'tuesday'}
#get
a={"city":"vja","country":"india"}
a.get("country")
'india'
a
{'city': 'vja', 'country': 'india'}
a["city"]
'vja'
a
{'city': 'vja', 'country': 'india'}
a.popitem()
('country', 'india')
a
{'city': 'vja'}
a={"idnos":[10,20,30],"names":["Meghana","Maggi","Megi"]}
print(a)
{'idnos': [10, 20, 30], 'names': ['Meghana', 'Maggi', 'Megi']}
type(a)
<class 'dict'>
a.keys()
dict_keys(['idnos', 'names'])
a.items()
dict_items([('idnos', [10, 20, 30]), ('names', ['Meghana', 'Maggi', 'Megi'])])
a.values()
dict_values([[10, 20, 30], ['Meghana', 'Maggi', 'Megi']])
a={"name":"Meghana","city":"vja","name":"Meghana"}
print(a)
{'name': 'Meghana', 'city': 'vja'}
a={"name":"Meghana","city":"vja","name":"Maggi"}
print(a)
{'name': 'Maggi', 'city': 'vja'}
a={"name":"Meghana","city":"vja","name1":"Meghana"}
print(a)
{'name': 'Meghana', 'city': 'vja', 'name1': 'Meghana'}
