Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a = 10
a
10
float(a)
10.0
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
bool(a)
True
bool(0)
False
b = 10.3
int(b)
10
complex(b)
(10.3+0j)
str(b)
'10.3'
list(b)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
bool(b)
True
c = 10+2j
int(c)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
complex(c)
(10+2j)
list(c)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    list(c)
TypeError: 'complex' object is not iterable
set(c)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    set(c)
TypeError: 'complex' object is not iterable
tuple(c)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    tuple(c)
TypeError: 'complex' object is not iterable
dict(c)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    dict(c)
TypeError: 'complex' object is not iterable
bool(c)
True
str(c)
'(10+2j)'
int(a)
10
s = 'codegnan'
a = '123'
list(s)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
list(a)
['1', '2', '3']
tuple(s)
('c', 'o', 'd', 'e', 'g', 'n', 'a', 'n')
set(s)
{'e', 'c', 'd', 'n', 'a', 'g', 'o'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
list= [1,2,3,4,4]
int(l)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    int(l)
NameError: name 'l' is not defined
float(l)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    float(l)
NameError: name 'l' is not defined
complex(l)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    complex(l)
NameError: name 'l' is not defined
str(l)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    str(l)
NameError: name 'l' is not defined
bool(l)
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    bool(l)
NameError: name 'l' is not defined
t =(1,2,3,3)
int(t)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
complex(t)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
str(t)
'(1, 2, 3, 3)'
set(t)
{1, 2, 3}
list(t)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    list(t)
TypeError: 'list' object is not callable
tuple(t)
(1, 2, 3, 3)
dict(t)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    dict(t)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
complex(t)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
bool(t)
True
s = (1,2,3,4,4)
s{1,2,3,4,4}
SyntaxError: invalid syntax
s{1,2,3,4,4}
SyntaxError: invalid syntax
int(s)
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
set(s)
{1, 2, 3, 4}
str(s)
'(1, 2, 3, 4, 4)'
list(s)
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    list(s)
TypeError: 'list' object is not callable
tuple(s)
(1, 2, 3, 4, 4)
dict(s)
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    dict(s)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
complex(s)
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    complex(s)
TypeError: complex() first argument must be a string or a number, not 'tuple'
bool(s)
True
float(s)
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'tuple'
d={1:2,2:4,3:6,4:6,5:10}
int(d)
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
str(d)
'{1: 2, 2: 4, 3: 6, 4: 6, 5: 10}'
set(d)
{1, 2, 3, 4, 5}
tuple(d)
(1, 2, 3, 4, 5)
list(d)
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    list(d)
TypeError: 'list' object is not callable
tuple(d)
(1, 2, 3, 4, 5)
dict(d)
{1: 2, 2: 4, 3: 6, 4: 6, 5: 10}
bool(d)
True
myvar = 10
MYVAR = 10
MyVar = 10
my_var = 10
myvar123 = 10
my.var = 10
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    my.var = 10
NameError: name 'my' is not defined
my@var = 10
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
m = 10
M = 10
m
10
M = 20
M
20
a = 10
b= 20
a
10
a+b
30
b-a
10
a*b
200
b/a
2.0
9/2
4.5
b//a
2
9//2
4
9%2
1
a%a
0
b%a
0
2**3
8
9**2
81
+ - % //  * / **
SyntaxError: invalid syntax
# operatots + - % //  * / **
#comparision operators
a<b
True
a>b
False
a<=b
True
A>=b
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    A>=b
NameError: name 'A' is not defined. Did you mean: 'a'?
a>=b
False
a==b
False
a!=b
True
c = 10
b = 20
a = 30
a
30
b
20
c
10
a=b=c=10
a
10
b
10
c
10
a =a+10
a
20
b =b+20
b
30
c =c+30
c
40
a +=10
a
30
b //=20
b
1
c//=300
c
0
c //=30
c
0
a,b,c =10,20,30
>>> a
10
>>> b
20
>>> b
20
>>> c
30
>>> a,b=ba
Traceback (most recent call last):
  File "<pyshell#145>", line 1, in <module>
    a,b=ba
NameError: name 'ba' is not defined. Did you mean: 'a'?
>>> a,b=b,a
>>> a
20
>>> # and or not
>>> # and or not
>>> a
20
>>> a= 10
>>> a
10
>>> a =11
>>> a
11
>>> a%2 ==0 and a<20
False
>>> a%2 ==0 or a<20
True
>>> a=31
>>> a%2 ==0 or a<20
False
>>> not a%2 ==0
True
>>> not a%2! ==0
SyntaxError: invalid syntax
>>> not a%2! =0
SyntaxError: invalid syntax
>>> not a%2!=0
False
