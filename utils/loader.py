import csv

def load_data(path):

    with open(path, "r") as file:

        reader = csv.reader(file)

        next(reader)

        return list(reader)