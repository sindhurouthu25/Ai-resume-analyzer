Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> with open("demo.txt","w") as f:
...     f.write("Hello World!\n)
...             
SyntaxError: unterminated string literal (detected at line 2)
>>> SyntaxError: unterminated string literal (detected at line 2)
KeyboardInterrupt
>>> with open("demo.txt","w") as f:
...     f.write("Hello World!\n")
...             f.write("python file handling example")
...             
SyntaxError: unexpected indent
>>> SyntaxError: unexpected indentwith open("demo.txt","w") as f:
...    with open("demo.txt","w") as f:
...     f.write("Hello World!\n")
...     f.write("python file handling example")
