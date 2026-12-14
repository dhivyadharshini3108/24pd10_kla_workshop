import json

def read_input(filename):
    with open(filename,"r") as file:
        data=json.load(file)
    return data

data = read_input("inputs/Milestone1_input (1).json")
print(data)

