import json

"""
store.py

Adds helper functions to store files
"""

def store_json(path, filename, obj):
    """
    store_file stores the json file at the given directory (or creates if path doesnt exist)
    
    :param path: directory originating from project root 
    :param filename: filename of json file
    """
    file = open(path + filename, "w")
    file.write(json.dumps(obj))
    file.close()

def store_file(path, filename, content):
    """
    store_file stores the file at the given directory (or creates if path doesnt exist)

    :param path: directory originating from project root 
    :param filename: filename 
    """
    file = open(path + filename, "w")
    file.write(content)
    file.close()