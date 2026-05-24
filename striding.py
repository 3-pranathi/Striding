Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="cloud computing"
a[::5]
'c u'
a[:6]
'cloud '
a[8:]
'mputing'
a[3:11]
'ud compu'
>>> a[::2]
'codcmuig'
>>> a[::7]
'cog'
>>> a[::1]
'cloud computing'
>>> a[5:12]
' comput'
>>> 
>>> #striding with num
>>> a="cloud computing"
>>> a[2:11:3]
'o m'
>>> a[3:15:4]
'uot'
>>> a[5:12:2]
' opt'
>>> a{1:10:5]
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
>>> a[1:10:5]
'lc'
>>> 
>>> #negative striding
>>> a="python course"
>>> a[-1:-9:-3]
'eu '
>>> a[-2:-12:-4]
'sch'
>>> a[-4:-13:-6]
'uh'
>>> a[-3:-9:-2]
'ro '
>>> 
>>> 
>>> #dos and donts in index,slicing,stiding
>>> a="pyhton course"
>>> a[7:4:2]
''
>>> #cant start with big number
>>> a[-9:-5:-2]
''
>>> #cant start with negative big num
>>> a{::-1}
SyntaxError: invalid syntax
>>> a[::-1]
'esruoc nothyp'
