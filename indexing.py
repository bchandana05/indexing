Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="chandanaboppana"
a[3]
'n'
a[6]
'n'
a[5]
'a'
a[7]
'a'
a[1]+a[2]+a[3]+a[4]+a[5]
'handa'
a= i am at friends house
SyntaxError: invalid syntax
a="i am at friend house"
a[0]
'i'
a[3]+a[4]
'm '
a[2]+a[3]
'am'
a[5]+a[6]
'at'
>>> a[8]+a[9]+a[10]+a[11]+a[12]+a[13]
'friend'
>>> a=i love python
SyntaxError: invalid syntax
>>> a="i love python"
>>> a[2]+a[3]+a[4]+a[5]
'love'
>>> a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
'python'
>>> a="time is very percious"
>>> a=a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]+a[21]
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a=a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]+a[21]
IndexError: string index out of range
>>> a=a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
>>> a="time is very percious"
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'percious'
>>> a[1]+a[2]+a[3]+a[4]
'ime '
>>> a[0]+a[1]+a[2]+a[3]
'time'
>>> #negative indexing
>>> a=work hard
SyntaxError: invalid syntax
>>> a="work hard"
>>> a[-6]+a[-7]+a[-8]+a[-9]
'krow'
>>> a[-9]+a[-8]+a[-7]+a[-6]
'work'
>>> a[-4]+a[-3]+a[-2]+a[-1]
'hard'
>>> a="i am learning python"
>>> a[-15]+a[-14]+a[-13]+a[-12]+a[-11]
'learn'
>>> a[-18]+a[-17]
'am'
