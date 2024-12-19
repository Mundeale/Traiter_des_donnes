import csv

# Ouvre un fichier CSV en mode écriture pour enregistrer les résultats
with open('output.html', 'w', newline='') as csv_file:
    # Ouvre le fichier CSV d'entrée en mode lecture
    with open('numeo.csv', 'r') as file:
        # Crée un objet DictReader pour lire les données du fichier source
        csv_reader = csv.DictReader(file)

        # Définit les noms des colonnes pour le fichier de sortie
        fieldnames = [
            'Classement', 'Ville', 'Indice de Qualité de Vie', 'Indice du Pouvoir d\'Achat',
            'Indice de Sécurité', 'Indice des soins de santé', 'Indice du Coût de la Vie',
            'Rapport Prix de l\'immobilier/Revenu', 'Indice du Temps de Trajet dans Trafic',
            'Indice de Pollution', 'Indice Climatique'
        ]
        
        # Crée un objet DictWriter pour écrire dans le fichier CSV de sortie
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        
        # Écrit les en-têtes dans le fichier CSV de sortie
        writer.writeheader()

        # Parcours chaque ligne dans le fichier source et écrit dans le fichier de sortie
        for row in csv_reader:
            writer.writerow({
                'Classement': row.get('Classement', ''),
                'Ville': row.get('Ville', ''),
                'Indice de Qualité de Vie': row.get('Indice de Qualité de Vie', ''),
                'Indice du Pouvoir d\'Achat': row.get('Indice du Pouvoir d\'Achat', ''),
                'Indice de Sécurité': row.get('Indice de Sécurité', ''),
                'Indice des soins de santé': row.get('Indice des soins de santé', ''),
                'Indice du Coût de la Vie': row.get('Indice du Coût de la Vie', ''),
                'Rapport Prix de l\'immobilier/Revenu': row.get('Rapport Prix de l\'immobilier/Revenu', ''),
                'Indice du Temps de Trajet dans Trafic': row.get('Indice du Temps de Trajet dans Trafic', ''),
                'Indice de Pollution': row.get('Indice de Pollution', ''),
                'Indice Climatique': row.get('Indice Climatique', '')
            })

print("Le programme a été applique")


res=dict()
file=open('numeo.csv','r')
csvreader=csv.DictReader(file)
for row in csvreader :
     try:
        res[row['dep']]=res[row['dep']]+1