#!/usr/bin/python3

import csv # Importe la bibliotheque csv utile pour lire les fichier csv et autre action en lien avec les fichier csv
htmlout=open("index.html", "w") # ouvre le fichier html mentionne dessus en mode ecrire ( write )
cssout=open("index.css", "w") # ouvre le fichier css mentionne dessus en mode ecrire ( write ) permet de gerér le design du site web

#//// Ecrit dans le fichier Html //////#
htmlout.write("<html><style>@import url('https://fonts.googleapis.com/css2?family=Ubuntu&display=swap');</style><head><title>Classement des pays</title><link rel='stylesheet' type='text/css' media='screen' href='index.css' /><link rel='icon' type='image/png' href='https://media.istockphoto.com/id/176195675/fr/photo/concept-globe-du-monde-et-de-styles-de-vie.jpg?s=612x612&w=0&k=20&c=qA4oC-otuCt7zbTPvxlaUWy7M3lKv7QBtn6fsGQzJoM=' /></head><body>")
htmlout.write('<img src="competence.png" alt="Image de fond" class="background-image">')
htmlout.write("<h1>Classement des pays en fonction de leurs conditions de vie <hr class='divider_projet'>Établie sur l'Indice de Qualité de Vie<hr class='divider_projet_2'></h1>")
htmlout.write('<link href="https://fonts.googleapis.com/css2?family=Chau+Philomene+One&display=swap" rel="stylesheet">')
#///////////////////////////////////////////////////////////// Html contenaire qui englobe les deux contenaire
htmlout.write("""<div class="container_primaire">
              <div class="container">
              <div class="titre_tableau">
              <h2>Analyse des Indices des Villes : Sécurité, Santé, Trafic, et Plus</h2>
              </div>
              <br>
              <div id='tableau' style='width: 100%;'><table style='width: 100%;'><thead><tr><th>Classement</th><th>Ville</th><th>Indice du Pouvoir d'Achat</th><th>Indice de Sécurité</th><th>Indice des soins de santé</th><th>Indice du Coût de la Vie</th><th>Rapport Prix de l'immobilier/Revenu</th><th>Indice du Temps de Trajet dans Trafic</th><th>Indice de Pollution</th><th>Indice Climatique</th></tr></thead><tbody></tbody></table></div>
              </div>
              <div class="container_2">
              <div class="titre_tableau_2">
              <h2>Quel pays a les meilleures conditions de vie ?</h2>
              </div>
              <br>
              <div id='tableau_2' style='width: 100%;'><table style='width: 100%;'><thead><tr><th>Classement</th><th>Indice de Qualité de Vie</th><th>Ville</th></tr></thead><tbody></tbody></table></div>
              </div>""")
#//// Ecrit dans le fichier css //////#
cssout.write("html { font-family: 'Chau Philomene One', sans-serif; } h1 { font-size: 40px; text-align:center;  border-top: 20px solid #00000000; border-bottom: 30px solid #00000000; background: rgba(0, 0, 0, 0.151); color: orange; }")
cssout.write(""".background-image {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    z-index: -1;
}""")

cssout.write(""".divider_projet {
    width: 910px;
    margin: 5px auto;
    border: 2px solid white;
             
}""")
cssout.write(""".divider_projet_2 {
    width: 555px;
    margin: 0 auto;
    border: 2px solid white;
             
}""")
#///////////////////////////////////////////////////////////// Css contenaire qui englobe les autre contenaire 
cssout.write(""".container_primaire {
            margin-left: auto; /* Centre à gauche */
            margin-right: auto; /* Centre à droite */
            margin-bottom: 1%;
            padding: 10px;
            display: flex;
            justify-content: space-between;  /* Espace entre les conteneurs */
            position: relative;
            width: 98%; /* Prend toute la largeur disponible */;
            height: 72vh;  /* La hauteur s'ajuste au contenu */
            max-height: 72vh;
        }""")
#///////////////////////////////////////////////////////////// Css Premier contenaire
cssout.write(""".container {
            color: white;
            margin-left: auto; /* Centre à gauche */
            margin-right: auto; /* Centre à droite */
            margin-bottom: auto; /* Centre horizontalement */
            padding: 10px;
            flex: 0 0 68%; /* Prend 68% de l'espace disponible */
            box-shadow: 0 0 10px rgb(236 236 236);
            position: relative;
            height: 69vh;
            max-height: 69vh;
        }""")
#/////////////////////////////////////////////////////////////
cssout.write(""".container_2 {
            color: white;
            margin-left: auto; /* Centre à gauche */
            margin-right: auto; /* Centre à droite */
            margin-bottom: auto; /* Centre horizontalement */
            padding: 10px;
            flex: 0 0 28%; /* Prend 30% de l'espace disponible */
            box-shadow: 0 0 10px rgb(236 236 236);
            position: relative;
            height: 69vh;
            max-height: 69vh;
        }""")
#/////////////////////////////////////////////////////////////
cssout.write("h2 { text-align:center; }")
cssout.write("#tableau {  overflow:scroll; width: 70%; height: 57vh; max-height: 57vh;  float:left; } thead > tr {  background-color:rgba(0, 0, 0, 0.151); ; color:white; } table { border-collapse: collapse; }")
cssout.write("#tableau_2 {  overflow:scroll; width: 70%; height: 57vh; max-height: 57vh;  float:left; } thead > tr {  background-color:rgba(0, 0, 0, 0.151); ; color:white; } table { border-collapse: collapse;}")
cssout.write("thead th { position: sticky; top: 0; background-color:rgba(0, 0, 0, 0.151); color:white; border-color: grey; } table tbody tr:nth-child(even) { background-color: #DCDCDC; }")
cssout.write("h3 { text-align:center; font-weight:bold; } p { visibility: hidden; } ")
#/////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////
print("Le programme a été applique")
#//////////////////////////////////////////////////////////////////// Partie Facultatif sert a avoir un fichier html avec le nom qu'on souhaite qui redirige vers le fichier index.html
#//////////////////////////////////////////////////////////////////// Le fichier par default s'appelle index parce que c'est le nom utilisé pour la page principale ou par défaut des site (c'est une convention utilisée par les serveurs web).
htmlout.close()
htmlout=open("Site_Final_Mohammed_El_Rida.html", "w") # ouvre le fichier html mentionne dessus en mode ecrire ( write )
htmlout.write("""<!DOCTYPE html>
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Redirection vers le fichier...</title>

  <!-- Redirection automatique vers le fichier après 3 secondes -->
  <meta http-equiv="refresh" content="0.2; url=index.html">
  <meta http-equiv="refresh" content="0.4; url=index.html">
  <meta http-equiv="refresh" content="0.8; url=index.html">
  <meta http-equiv="refresh" content="1.2; url=index.html">


  <style>
    body {
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
      font-family: Arial, sans-serif;
      background-color: #f0f0f0;
    }
    .message {
      text-align: center;
    }
  </style>
</head>
<body>
  <div class="message">
    <h1>Vous allez etre redirigé dans quelque instant...</h1>
    <p>La redirection ne fonctionne pas ?, <a href="index.html">cliquez ici pour accéder au fichier</a>.</p>
  </div>
</body>
</html>
 """)