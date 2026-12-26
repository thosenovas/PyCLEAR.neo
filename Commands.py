
try:
    import sys 
    sys.path.append("libs")
    import questionary, PyExplorer as pyex, json, time, os
except Exception as e:
    print('There was a problem with importing libraries.')
    print('Exiting in 3 sec...')
    print("Error message: ", e)
    time.sleep(3)
    pass
system = '' # default inputs
username = os.getlogin()

"""Config"""
public_path = "C:/Users/Public/Documents"
win_path = f"C:/Users/{username}/Documents"
linux_path = f"/home/{username}/Documents"
paths = [win_path, linux_path, public_path]
try:
    for path in paths:
        if os.path.isdir(path) == True: #Finds your path
            config_path = path+'/PyCLEAR/config/'+'config.json'
            
            with open(config_path, "r") as file:
                config = json.load(file)
        else:
            pass
except Exception as e:
    print('Unable to search your paths.')
    print(e)
    config_path = None
if config_path == None:
    pass #доделаем

def folder_create(path): # Also creates json btw
    config = { # Blank config
    }
    folder_name = path
    os.makedirs(folder_name, exist_ok=True)
    with open(f"{config_path + "config.json"}", "w") as file:
        json.dump(config, file, indent=4) #config is a file with paths

def init(system):
    global config_path
    if config_path == '':
        answer = questionary.rawselect(
        "Do you want to use configs to save your paths?",
        choices=["Yes", "No (require setting path every time)"],
        ).ask()

        if answer == 'Yes':

            if os.path.isdir(win_path): # Windows path
                config_path = win_path+'/PyCLEAR/config/'
                folder_create(config_path)
                print('Saved PyCLEAR config to Documents')

            elif os.path.isdir(linux_path): # Linux path
                config_path = linux_path+'/PyCLEAR/config/'
                folder_create(config_path)
                print('Saved PyCLEAR config to Documents')

            else:
                print("There is a problems with your user folder. Using public...") # Path not found
                path = 'C:/Users/Public/Documents'
                if os.path.isdir(path):
                    config_path = path+'/PyCLEAR/config/'
                    folder_create(config_path)
                    print(f"Your current config path - {config_path}")
                else:
                    print('Program cannot find your public path.')
        else:
            pass
        return config_path


#config_path = init(system)


"""End"""

"""Commands"""

def pyclear():
    reset_option = ''
    notation = '' # default inputs
    notation_quit = True
    paragraphing = True # toogles writing mode
    print("PyCLEAR session // For stoping paragraphing write '!q'")

    if notation == '': # checks first input
        notation = input()

    if notation == '!q': # if it's blank, you're skipping 'anything special' page
        paragraphing == False
        notation_quit = False   
        special_commands = ''
        notation = ''

    else:
        while paragraphing == True: # works while you will not write !q
            notation_1 = input()                     
            if notation_1 == '!q': # stops cycle                                 
                paragraphing = False
            else:                                                           
                notation = notation + '\n' + notation_1                    
    if notation_quit == True:
        special_commands = input('Anything special? Write +/- \n')
    if special_commands == '-':
        print(notation)
    elif special_commands == '':
        print('')
    elif special_commands == "+":
        try:
            special = input("Enter a command (e.g., .title(), .upper(), .lower()) \n ")
            notation = eval(f"notation{special}")
            print(notation)
        except Exception as error:
            print("Something went wrong while processing your command:")
            print(f"Error: {error}")
            print("Please try again. Write 'printerror' to continue from last action")
    else:
        print("You've made a mistake.  Please, write '+' or '-'. Telling you your input")
        print(notation)   
    paragraphing = True
    notation_quit = True
    print("Command complete. If you don't like your input, use 'printerror' To save file use 'save'")

def chdir():
    answer = questionary.rawselect(
    "Do you want to change default save folder?",
    choices=["Yes", "No"],
    ).ask().lower()
    if answer == 'yes':
        answer = pyex.ask_folder_path()
        print(f'You choose "{answer}"')
        config['save_path'] = answer
        writeconfig()
    else:
        pass

def writeconfig():
    with open(f'{config_path}', 'w', encoding='utf-8') as file:
        json.dump(config, file, ensure_ascii=False, indent=4)
    
def help():
    print('\n This program was created by ForceNova. The main function is editing text into caps, queen-like text, and no-caps text.')
    print('\n List of commands: \n')
    print('chdir // Changes save folder')
    print('help // List of available programs')
    print('pyclear // Enters PyCLEAR session')
    print('config // shows your PyCLEAR status and saved paths')
