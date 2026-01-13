import json

"""
load.py

Adds helper functions to load different files like JSON and .docx. 
"""

def load_json(path, filename):
    """
    load_json get the object of a json file at the given location.
    
    :param path: directory originating from project root 
    :param filename: filename of json file
    """
    with open(path + filename) as f:
        return json.load(f)

def load_file(path, filename):
    """
    load_file loads the contents of a file at a given location.

    :param path: directory originating from project root 
    :param filename: filename 
    """
    file = open(path + filename)
    content = file.read()
    file.close()
    return content