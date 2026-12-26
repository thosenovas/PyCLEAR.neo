
import Commands as com, time, PyExplorer 
from PyExplorer import system
import time

pyclear = True

com.init(system)
print(f"PyCLEAR V.1.0 {system}; Write 'help' for programs list.") # Welcome messages

#terminal
while pyclear == True:
    command = input('Please, write your command: ').lower().lstrip().rstrip()
    if command in ('!q', 'exit'): # Checks if you wanna exit
        pyclear = False
    else:
        try:
            eval(f'com.{command}()') 
        except Exception as e:
            print('Unknown command. Try again')
            print(e)  # for logs
            