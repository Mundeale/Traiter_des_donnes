import csv

def afficher_tout():
 file = open('villes-france.csv', 'r')
 csvreader = csv.DictReader(file)
 header=next(csvreader)
 print(header)
 for row in csvreader:
     print(row)

file = open('villes-france.csv', 'r')
csvreader = csv.DictReader(file)
for row in csvreader:
     print(row)
     break