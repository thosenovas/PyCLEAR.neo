
import Commands as com, time
from PyExplorer import system
from Commands import defs # a list of avaliable defs

com.init(system)
print(f"PyCLEAR V.1.0 {system}; Write 'help' for programs list.") # Welcome messages

#terminal
while True:
    try:
        command = input('Please, write your command: ').lower().lstrip().rstrip()
        if command in defs:
            try:
                eval(f'com.{command}()')
            except Exception as e:
                print('An error occured while executing the command:')
                print(e) # for logs
        elif command in ("!q", 'exit', 'break'):
            break
        else:
            print("Unknown command. Try again")
    except KeyboardInterrupt:
        break
    