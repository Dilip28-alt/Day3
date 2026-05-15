Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=2
b=4
a&b
0

a=5
b=7
a&b
5

bin(2)
'0b10'
bin(4)
'0b100'
bin(5)
'0b101'
bin(7)
'0b111'
a=3
b=6
a&b
2

a=8
b=9
a&b
8

bin(2)&bin(4)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    bin(2)&bin(4)
TypeError: unsupported operand type(s) for &: 'str' and 'str'
type(bin)
<class 'builtin_function_or_method'>



a=4
b=6
a|b
6
a=8
b=10
a|b
10
a=7
~a
-8
>>> a=6
>>> b=8
>>> a^b
14
>>> a=2
>>> b=4
>>> a^B
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a^B
NameError: name 'B' is not defined. Did you mean: 'b'?
>>> a=2
>>> b=4
>>> a^b
6
>>> a=5
>>> a<<2
20
>>> a=5
>>> a>>2
1
>>> a>>1
2
>>> a=7
>>> a>>2
1
>>> a=8
>>> a>>3
1
