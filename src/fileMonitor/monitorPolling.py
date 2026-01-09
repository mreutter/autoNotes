import os
import time
import difflib

# Limited to one file
file_path = "./Files/file.txt"
file = open(file_path, "rt")
old_state = file.read().split("\n")
file.close()
new_state = ""

differ = difflib.Differ()

# Create a scope map ->
# The identifier maps to the range of line indices


# Class Regex
classDeclReg = r"(public|private|protected|private\s+protected|protected\s+internal|internal|external)\s+(abstract )?\s*(class|interface)\s+(\w*)\s*:?\s*(?:(?:\w|,|\s)*)?"
methodDeclReg = r"(?:public|private|protected|private\s+protected|protected\s+internal|internal|external)\s+(?:async|override|new|abstract)?\s+(?:\w*)\s+(\w*)\s*\((?:\s|\w|,|=|-|\")*\)\s*\{(?:\n)?((?:\s|\S)*)\}(?:\w*)\s*(?=\w|\}\n)"
methodImpReg = r"(?:public|private|protected|private\s+protected|protected\s+internal|internal|external)\s+(?:async|override|new|abstract)?\s+(?:\w*)\s+(\w*)\s*\((?:\s|\w|,|=|-|\")*\)\s*\{(?:\n)?((?:\s|\S)*)\}(?:\w*)\s*(?=\w|\}\n)"
classImpReg = r"(?:public|private|protected|private\s+protected|protected\s+internal|internal|external)\s+(?:abstract )?\s*(?:class|interface)\s+(?:\w*)\s*:?\s*(?:(?:\w|,|\s)*)?\s*\{(?:\n)?((?:\s|\S)*)\}(?:\w*)\s*(?=\w|$)"

def detect_file_changes(file_path, interval=5):
    """
    pydoc
    """
    global old_state
    last_modified = os.path.getmtime(file_path)
    while True:
        current_modified = os.path.getmtime(file_path)
        if current_modified != last_modified:
            print("File has changed!")
            file = open(file_path, "rt")
            new_state = file.read().split("\n")
            file.close()
            changes = differ.compare(old_state, new_state)
            old_state = new_state
            new_state = ""

            #get difference
            for i in changes:
                print(i)

            last_modified = current_modified
        time.sleep(interval)

# Usage
detect_file_changes(file_path)