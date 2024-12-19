#!/usr/bin/python3

import csv 

htmlout=open("El_Mansouri_Ayoub-SAE15.html", "w")
cssout=open("El_Mansouri_Ayoub-SAE15.css", "w")
cssout.write("html { font-family: 'Ubuntu', sans-serif; } h1 { text-align:center;  border-top: 10px solid #000000; border-bottom: 10px solid #000000; background: black; color: white; }")
cssout.write("h2 { text-align:center; } #tableau {  overflow:scroll; width: 100%; height: 70%;  float:left; } thead > tr {  background-color:grey; color:white; } table { border-collapse: collapse; }")
cssout.write("thead th { position: sticky; top: 0; background-color:grey; color:white; border-color: grey; } table tbody tr:nth-child(even) { background-color: #DCDCDC; }")
cssout.write("h3 { text-align:center; font-weight:bold; } p { visibility: hidden; } ")

htmlout.write("<html><style>@import url('https://fonts.googleapis.com/css2?family=Ubuntu&display=swap');</style><head><title>Les sites par communes | 1</title><link rel='stylesheet' type='text/css' media='screen' href='El_Mansouri_Ayoub-SAE15.css' /><link rel='icon' type='image/png' href='https://cdn-icons.flaticon.com/png/512/5082/premium/5082293.png?token=exp=1641666808~hmac=7433efde155ffc167672d587c245a03d' /></head><body>")
htmlout.write("<h1>Les sites informatiques des communes françaises</h1>")
htmlout.write("<h2>Le tableau généré</h2><div id='tableau'><table><thead><tr><th>Commune</th><th>Code Insee</th><th>url</th><th>Catégorie</th><th>Population</th><th>Site</th><th>https</th><th>Serveur</th><th>Version du serveur</th><th>Application</th><th>Version de l'application</th><th>Langage</th><th>Version du langage</th><th>Latitude</th><th>Longitude</th></tr></thead>")
file=open("ville_secu_informatique_centroide.csv", "r")
csvreader=csv.DictReader(file)
for row in csvreader:
	s="<tr><td>"+row["Commune"]+"</td><td>"+row["Code Insee"]+"</td><td>"+"<a style='color:000000;' href ='"+row["url"]+"' </a>"+row["url"]+"</td><td>"+row["Catégorie"]+"</td><td>"+row["Population"]+"</td><td>"+row["Site"]+"</td><td>"+row["https"]+"</td><td>"+row["Serveur"]+"</td><td>"+row["Version du serveur"]+"</td><td>"+row["Application"]+"</td><td>"+row["Version de l'application"]+"</td><td>"+row["Langage"]+"</td><td>"+row["Version du langage"]+"</td><td>"+row["Latitude"]+"</td><td>"+row["Longitude"]+"</td><td>"
	htmlout.write(s)
htmlout.write("</table></div><p>aaa</p>")
htmlout.write("<h3><a style='color:000000;' href='El_Mansouri_Ayoub-SAE15_2.html'>Cliquez ici pour aller à la page 2/2</a></h3></body></html>")
file.close()
htmlout.close()

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def calcul(filename):
	res=dict()
	file=open(filename, "r")
	csvreader=csv.DictReader(file)
	for row in csvreader:
		try:
			res[row["Serveur"]]=res[row['Serveur']]+1
		except:
			res[row["Serveur"]]=1
	return(res)
	file.close()			
	
mon_dico = calcul("ville_secu_informatique_centroide.csv")

final = {k: v for k, v in sorted(mon_dico.items(), key=lambda item: item[1],reverse=True)}

def dict2csv(d, filename, header):
	assert isinstance(header, list) and len(header)==2
	csvfile = open(filename + ".csv", "w")
	writer = csv.DictWriter(csvfile, fieldnames=header)
	writer.writeheader()
	for  key,value in d.items():
		writer.writerow({header[0]: key, header[1] : value})
	csvfile.close()

dict2csv(final, "phase_calcul", ["Serveur" , "Nombre d'utilisations"])

def calcul2(filename):
	res=dict()
	file=open(filename, "r")
	csvreader=csv.DictReader(file)
	for row in csvreader:
		if row['Catégorie'] == "Pas à jour" and int(row['Population']) > 60000:
			res[row["Commune"]] = row["Population"]
	return(res)
	file.close()
	
my_dico= calcul2("ville_secu_informatique_centroide.csv")

finnall = {k: v for k, v in sorted(my_dico.items(), key=lambda item: item[0],reverse=False)}


dict2csv(finnall, "phase_calcul_2", ["Commune" , "Population"])
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

htmlout2=open("El_Mansouri_Ayoub-SAE15_2.html", "w")
cssout2=open("El_Mansouri_Ayoub-SAE15_2.css", "w")
cssout2.write("html { font-family: 'Ubuntu', sans-serif; } h1 { text-align:center;  border-top: 10px solid #000000; border-bottom: 10px solid #000000; background: black; color: white; }")
cssout2.write("thead > tr {  background-color:grey; color:white; } table { border-collapse: collapse; }")
cssout2.write("thead th { position: sticky; top: 0; background-color:grey; color:white; border-color: grey; } table tbody tr:nth-child(even) { background-color: #DCDCDC; }")
cssout2.write("#calcul { margin-left: 20%; margin-top: 2%; display: inline-table;} ")
cssout2.write("#calcul2 { margin-left: 20%; margin-top: 2%; display: inline-table; } h3 { text-align:center; margin-top:5%; font-weight:bold; }")

htmlout2.write("<html><style>@import url('https://fonts.googleapis.com/css2?family=Ubuntu&display=swap');</style><head><title>Les sites par communes | 2</title><link rel='stylesheet' type='text/css' media='screen' href='El_Mansouri_Ayoub-SAE15_2.css' /><link rel='icon' type='image/png' href='https://cdn-icons.flaticon.com/png/512/5082/premium/5082293.png?token=exp=1641666808~hmac=7433efde155ffc167672d587c245a03d' /></head><body>")
htmlout2.write("<h1>Les sites informatiques des communes françaises</h1>")

htmlout2=open("El_Mansouri_Ayoub-SAE15_2.html", "a")
file=open("phase_calcul.csv", "r")
htmlout2.write("<div id='calcul'><table><caption><h3>Les serveurs les plus utilisés par ordre décroissant</h3></caption><thead><tr><th>Serveur</th><th>Nombre d'utilisations</th></tr></thead>")
csvreader2=csv.DictReader(file)
for row in csvreader2:
	t ="<tr><td>"+row["Serveur"]+"</td><td>"+row["Nombre d'utilisations"]+"</td><td>"
	htmlout2.write(t)
file.close()
htmlout2.write("</table></div>")
htmlout2.close()

htmlout2=open("El_Mansouri_Ayoub-SAE15_2.html", "a")
file=open("phase_calcul_2.csv", "r")
htmlout2.write("<div id='calcul2'><table><caption><h3>Communes de plus de 60 000 habitants dont le site n'est pas à jour</h3></caption><thead><tr><th>Commune</th><th>Population</th></tr></thead>")
csvreader2=csv.DictReader(file)
for row in csvreader2:
	q ="<tr><td>"+row["Commune"]+"</td><td>"+row["Population"]+"</td><td>"
	htmlout2.write(q)
file.close()
htmlout2.write("</table></div>")
htmlout2.write("<h3><a style='color:000000;' href='El_Mansouri_Ayoub-SAE15.html'>Cliquez ici pour aller à la page 1/2</a></h3></body></html>")
htmlout2.write("</body></html>")

#!/usr/bin/env python

import csv
from collections import defaultdict
filename = raw_input("Entrez le nom du fichier: ")
with open(filename, 'rb') as csvfile:
	reader = csv.reader (csvfile, delimiter=';')
	headers = reader.next() 
	data = defaultdict(list)
	counts = defaultdict(int)
	num_lines = 0
	
	for row in reader:
		num_lines +=1 
		for i, value in enumerate(row):
			if value:
				try:
					data [headers[i]].append(float(value))
					counts [headers[i]] += 1
				except ValueError:
					pass


for header in headers:
	if counts [header] == 0:
		print("****Informations sur la colonne", header)
		print("Nombre de lignes:", num_lines)
		print("Nombre de valeurs manquantes: ", num_lines)
		print("statistiques non disponibles")
		print("Nombre de valeurs distinctes: 0")
	else:
		values = data[header] 
		distinct_values = set(values)
		print("*** Informations sur la colonne", header)
		print("Nombre de lignes:", num_lines)
		print("Nombre de valeurs manquantes: ", num_lines - counts[header])
		print("Min={:.6f}, Max={:.6f}, Moyenne={:.-1f}".format(min(values), max(values), sum (values) / len(values)))
		print("Nombre de valeurs distinctes: ", len (distinct_values))
		print("")