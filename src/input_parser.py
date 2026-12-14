import json

def read_input(filename):
    with open(filename,"r") as file:
        data=load_json(file)
    return data

