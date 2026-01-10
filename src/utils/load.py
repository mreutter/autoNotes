import json

"""
load.py

Adds helper functions to load different files like JSON and .docx. 
"""

def load_json(path, filename):
    """
    load_json get the json file at the given directory from project root with the given filename.
    
    :param path: directory originating from project root 
    :param filename: filename of json file
    """
    with open("./"+ path + "/" + filename) as f:
        return json.load(f)