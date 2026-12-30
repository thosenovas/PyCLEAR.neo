
import sys
import json
import time
import os
from pathlib import Path

sys.path.append("libs")
import questionary
import PyExplorer as pyex

defs = ["chdir", "pyclear", "save", "read", "config", "help"] # a list of avaliable defs

system = ''
notation = ''
username = os.environ.get("USERNAME") or os.environ.get("USER") or "user"

"""Config"""
config_dir = Path.home() / "Documents" / "PyCLEAR" / "config"
config_file = config_dir / "config.json"
config_path = str(config_file)
settings = {"save_path": str(Path.home() / "Documents" / "PyCLEAR")}


def writeconfig():
    config_dir.mkdir(parents=True, exist_ok=True)
    config_file.write_text(json.dumps(settings, ensure_ascii=False, indent=4), encoding="utf-8")


def init(system):
    config_dir.mkdir(parents=True, exist_ok=True)
    if config_file.is_file():
        try:
            loaded = json.loads(config_file.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                settings.update(loaded)
        except (json.JSONDecodeError, OSError) as error:
            print(f"Config could not be loaded; defaults will be used: {error}")
    save_path = settings.get("save_path")
    if not isinstance(save_path, str) or not save_path.strip() or not os.path.isdir(save_path):
        settings["save_path"] = str(Path.home() / "Documents" / "PyCLEAR")
    os.makedirs(settings["save_path"], exist_ok=True)
    writeconfig()
    return settings


"""End"""

"""Commands"""

def pyclear():
    global notation
    reset_option = ''
    notation = '' # default inputs
    notation_quit = True
    paragraphing = True # toogles writing mode
    print("PyCLEAR session // For stoping paragraphing write '!q'")

    while True:
        if notation == '': # checks first input
            notation = input()

        if notation == '!q': # if it's blank, you're skipping 'anything special' page
            notation_quit = False   
            special_commands = ''
            notation = ''
            break

        else:
            while paragraphing == True: # works while you will not write !q
                notation_1 = input()                     
                if notation_1 == '!q': # stops cycle                                 
                    break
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
        break
    paragraphing = True
    notation_quit = True
    print("Command complete. If you don't like your input, use 'printerror' To save file use 'save'")

def chdir():
    answer = questionary.rawselect(
        "Do you want to change default save folder?",
        choices=["Yes", "No"],
    ).ask()
    if answer == "Yes":
        answer = pyex.ask_folder_path()
        if answer:
            settings["save_path"] = answer
            writeconfig()
            print(f'Save folder set to "{answer}"')

def save():
    if not notation:
        print("There is no text to save.")
        return
    filename = input("Enter filename (without .txt): ").strip()
    if not filename:
        print("Filename cannot be empty.")
        return
    path = Path(settings["save_path"]) / f"{filename}.txt"
    try:
        path.write_text(notation, encoding="utf-8")
        print(f"Saved to {path}")
    except OSError as error:
        print(f"Could not save file: {error}")


def read():
    filename = input("Enter filename (without .txt): ").strip()
    if not filename:
        print("Filename cannot be empty.")
        return
    path = Path(settings["save_path"]) / f"{filename}.txt"
    try:
        global notation
        notation = path.read_text(encoding="utf-8")
        print(notation)
    except OSError as error:
        print(f"Could not read file: {error}")


def config():
    print(f"Config file: {config_file}")
    print(f"Save folder: {settings.get('save_path', '(not set)')}")


def help():
    print('\n This program was created by ForceNova. The main function is editing text into caps, queen-like text, and no-caps text.')
    print('\n List of commands: \n')
    print('chdir // Changes save folder')
    print('help // List of available programs')
    print('pyclear // Enters PyCLEAR session')
    print('save // Save current text')
    print('read // Read a text file')
    print('config // Shows config file and saved folder')
