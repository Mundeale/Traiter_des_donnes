#!/usr/bin/python3

import csv

# Question B
"""
def nb_ville(filename):
	res=dict()
	file=open(filename,"r")
	csvreader=csv.DictReader(file)
	for row in csvreader:
		try:
			res[row['dep']]=res[row['dep']]+1
		except:
			res[row['dep']]=1
	return(res)
	file.close()
#print(nb_ville("villes-france.csv"))

# Question C

def dict2csv(d, filename, header):
	assert isinstance(header, list) and len(header)==2
	csvfile = open(filename + ".csv", "w")
	writer = csv.DictWriter(csvfile, fieldnames=header)
	writer.writeheader()
	for  key,value in d.items():
		writer.writerow({header[0]: key, header[1] : value})
	csvfile.close()

#dict2csv(nb_ville("villes-france.csv") , "fichierencsv", ["dep" , "nb_ville"])
"""
# Question D

def incIndex(start, end):
	assert isinstance (start, int) and start>0
	assert isinstance (end, int)
	return ((end-start)/start)

def getTopDynCity(filename):
	file=open(filename, 'r')
	csvreader=csv.DictReader(file)
	maxIncIndex=0
	dynCity=dict()
	for row in csvreader:
		try:
			index= incIndex(int(row['hab 1999']),int(row['hab 2012']))
			if (index>maxIncIndex):
				maxIncIndex=index
				dynCity=row
		except:
			continue

	return(dynCity, maxIncIndex)

print(getTopDynCity("villes-france.csv"))

"""
#Question E

#Question F 
#Question G
#def dep2html(dep):
htmlout=open("page.html", "w")
cssout=open("page.css", "w")
cssout.write("h1 { text-align:center; }")
cssout.write(" div { overflow:scroll; border:#FFFFFF 1px solid; width: 500px; height: 750px; }")
htmlout.write("<html><head><link rel='stylesheet' type='text/css' media='screen' href='page.css' /></head><body>")
htmlout.write("<h1>Les villes françaises</h1>")
htmlout.write("<div><table><thead><tr><th>Département</th><th>Ville</th><th>Surface</th><th>Habitants 2012</th><th>Habitants 1999</th></tr></thead>")
file=open("villes-france.csv", "r")
csvreader=csv.DictReader(file)
for row in csvreader:
	s="<tr><td>"+row["dep"]+"</td><td>"+row["nom"]+"</td><td>"+row["surf"]+"</td><td>"+row["nb_hab_2012"]+"</td><td>"+row["nb_hab_1999"]+"</td><td>"
	htmlout.write(s)
htmlout.write("</table></div></body></html>")
	
#dep2html("93")
"""