import csv

def afficher_dep():
    file = open('villes-france.csv', 'r')

    reader = csv.DictReader(file) # objet qui nous permet de lire le fichier csv
                              # facilement

    for dico_row in reader:
        if (int(dico_row['nb_hab_1999']) > 1000):
            print(dico_row['nom'], dico_row['dep'])


def nb_hab():
    file = open('villes-france.csv', 'r')

    reader = csv.DictReader(file) # objet qui nous permet de lire le fichier csv
                              # facilement

    for ville in reader:
        print(ville['nb_hab_1999'])



#### b.0) ####


def nb_villes_pour_dep(dep_cherche):
    """ Retourne le nombre de villes dans le département {dep_cherche}"""
    file = open('villes-france.csv', 'r')

    reader = csv.DictReader(file) # objet qui nous permet de lire le fichier csv
                              # facilement
    nb_villes = 0

    for ville in reader:
        if (ville['dep'] == dep_cherche):
            nb_villes = nb_villes + 1
        
    return nb_villes





#### b) ####

def dico_nb_villes_par_dep():
    """Retourne un dictionnaire dont les clés sont les départements et les
    valeurs sont le nombre de ville dans chaque département"""
    file = open('villes-france.csv', 'r')

    reader = csv.DictReader(file) # objet qui nous permet de lire le fichier csv
                                  # facilement
    nb_ville_par_dep = {}

    for ville in reader:
        departement = ville['dep']

        if departement in nb_ville_par_dep:
            nb_ville_par_dep[departement] = nb_ville_par_dep[departement] + 1
        else:
            nb_ville_par_dep[departement] = 1

    
    return nb_ville_par_dep

#appel de la fonction
#nb_villes_pour_dep('2A')


#### c) ####

def dict2csv(d, filename, header):
    """ Prend en entrée un dictionnaire {d} et crée un fichier
        CSV avec deux colonnes qui correspondent respectivement
        aux clés et aux valeurs"""
    file = open(filename, 'w')

    writer = csv.DictWriter(file, fieldnames=header)

    writer.writeheader()

    for key, value in d.items():
        ligne = {header[0] : key, header[1] : value}
        writer.writerow(ligne)

    file.close()
        

d = {"tulipe":"fleur", "table":"meuble"}
filename = 'definitions.csv'
header = ['nom', 'definition']

#### d) ####

def taux_crois(start,end):
    """Calcul le taux de croissance entre {start} et {end}. Renvoie
    une erreur si un des arguments n'est pas un int et si {start} est nul."""
    assert isinstance(start,int) and start>0
    assert isinstance(end,int)
    return ((end-start)/start)

def getTopDynCity(filename):
    """Renvoie le dictionnaire décrivant la ligne de la ville avec le
    plus grand taux de croissance dans le fichier {filename}"""
    file=open(filename,'r')
    csvreader=csv.DictReader(file)
    max_taux=0
    max_ville=dict() #dictionnaire vide
    for ville in csvreader:
        try:
            taux = taux_crois(int(ville['nb_hab_1999']),int(ville['nb_hab_2012']))
        except:
            continue
        if (taux > max_taux):
            max_taux = taux
            max_ville = ville #Ici {ville} est un dictionnaire


    return(max_ville,max_taux)

# getTopDynCity('villes-france.csv')

#### e) ####

def splitByDep(filename):
    """Sépare le fichier {filename} en plusieurs fichiers, un pour chaque
    département"""
    file=open(filename,'r')
    csvreader=csv.DictReader(file)
    header=next(csvreader)
    openFiles=dict() #Dictionnaire qui stocke les readers des fichiers
    for ville in csvreader:
        dep = ville['dep']
        if dep in openFiles.keys():
            openFiles[dep].writerow(ville)
        else:
            outfile=open(dep+"-villes.csv","w")
            writer = csv.DictWriter(outfile , fieldnames=header)
            writer.writeheader()
            writer.writerow(ville)
            openFiles[dep] = writer

#splitByDep('villes-france.csv')          

#### f) ####

def displayBigCity(dep):
    """Affiche a partir du fichier {dep}+"-villes.csv" les villes dans
    le département {dep} avec plus de 50.000 habitants."""
    try:
        file=open(dep+"-villes.csv","r")
    except:
        print("unknown departement "+str(dep))
        return 0
    
    csvreader=csv.DictReader(file)
    for ville in csvreader:
        if int(ville['nb_hab_2012']) > 50000:
            print(ville["nom"]+" "+ville['nb_hab_2012'])
    file.close()

#displayBigCity('2A')

#### g) ####

def dep2html(dep):
    '''Crée un fichier html contenant un tableau des villes dans le
       département {dep} avec leur population, ainsi qu'un graphique
       en barre de ces ville, en rouge pour les villes de plus de
       50.000 habitants et en bleu pour les autres. '''
    file_csv = open('villes-france.csv', 'r')

    reader_csv = csv.DictReader(file_csv)

    file_html = open('index.html', 'w')

    file_html.write('''<!DOCTYPE html>
                        <html>
                        <head>
                        <meta charset='utf-8'>
                        <style>
                        table{
                            border: 1px solid;
                        }
                        </style>
                        <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/2.9.4/Chart.js">
                        </script>
                        <!-- on télécharge la librairie chart.js -->
                        </head>
                        <body>
                        <table>
                        <tr>
                        <th>Nom</th>
                        <th>Nb habitants 1999</th>
                        <th>Nb habitants 2012</th>
                        </tr>
                        ''')

    noms_villes = []
    pop_villes_2012 = []
    pop_villes_1999 = []
    for ville in reader_csv:
        if ville['dep'] != dep:
            continue

        nom = ville['nom']

        noms_villes.append(nom)
        
        nb_hab_2012 = ville['nb_hab_2012']
        nb_hab_1999 = ville['nb_hab_1999']

        pop_villes_2012.append(nb_hab_2012)
        pop_villes_1999.append(nb_hab_1999)

        
        file_html.write(f'''<tr>
                        <td> {nom} </td>
                        <td> {nb_hab_1999} </td>
                        <td> {nb_hab_2012} </td>
                        </tr>''')

    file_html.write('''</table>
                         <canvas id="myChart" style="width:100%;max-width:700px"></canvas>
                        </body>
                        ''')

    str_noms_villes = str(noms_villes)
    str_pop_villes_1999 = str(pop_villes_1999)
    str_pop_villes_2012 = str(pop_villes_2012)
    file_html.write(f'''
                        <script>
                        const xValues = {str_noms_villes};
			const yValues_1999 = {str_pop_villes_1999};
			const yValues_2012 = {str_pop_villes_2012};
			''')
			

    file_html.write('''
			new Chart("myChart", {
  			type: "bar",
  			data: {
  			  labels: xValues,
   				 datasets: [{
   				 label: '1999',
   				 backgroundColor: 'blue',
      				data: yValues_1999
    			},
    			{
                                    label:'2012',
   				 backgroundColor: 'yellow',
      				data: yValues_2012
    			}]
  			}
			});
                        </script>
                        </html>
                        ''')
    

    file_html.close()



### Exemple d'usage ###

#dep2html('93') #On fait bien attention au fait que l'argument {dep} est une
               #string car tous ce que l'on reçoit de la lecture du
               #csv (nom de la ville, numéro du dép, population, etc.)
               #est du type str.


    












