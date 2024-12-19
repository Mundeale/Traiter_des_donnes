import csv



def nb_ville_dep(filename):

	res=dict()
	file=open(filename,'r')
	csvreader=csv.DictReader(file)
	for row in csvreader:
		try:
			res[row['dep']]=res[row['dep']]+1
		except:
			res[row['dep']]=1
	return(res)



def dict2csv(d,filename,header):
	assert isinstance(d,dict)
	assert isinstance(filename,str) and len(str)>1
	assert isinstance(header,list) and len(header)==2 and isinstance(header[0],str) and isinstance(header[1],str)
	csvfile=open(filename,"w")
	writer = csv.DictWriter(csvfile, fieldnames=header)
	writer.writeheader()
	for k,v in d.items():
		aux_d=dict()
		aux_d[header[0]]=k
		aux_d[header[1]]=v 
		writer.writerow(aux_d)
	csvfile.close()




	
def incIndex(start,end):
	assert isinstance(start,int) and start>0
	assert isinstance(end,int)
	return ((end-start)/start)

def getTopDynCity(filename):
	file=open(filename,'r')
	csvreader=csv.DictReader(file)
	maxIncIndex=0
	dynCity=dict()
	for row in csvreader:
		try:
			index= incIndex(int(row['hab 1999']),int(row['hab 2012']))
			if (index>maxIncIndex):
				maxIncIndex=index
				dynCity= row
		except:
			continue
		
	return(dynCity,maxIncIndex)

def splitByDep(filename):
	file=open(filename,'r')
	csvreader=csv.DictReader(file)
	header=next(csvreader)
	openFiles=dict()
	for row in csvreader:
		dep = row['dep']
		if dep in openFiles.keys():
			openFiles[dep].writerow(row)
		else:
			outfile=open(dep+"-villes.csv","w")
			writer = csv.DictWriter(outfile , fieldnames=header)
			writer.writeheader()
			writer.writerow(row)
			openFiles[dep]=writer


def displyBigCity(dep):
	dep=str(dep)
	try:
		file=open(dep+"-villes.csv","r")
		csvreader=csv.DictReader(file)
		for row in csvreader:
			if int(row['hab 2012']) > 100000:
				print(row["nom"]+" "+row['hab 2012'])
		file.close()
	except:
		print("unknown departement "+str(dep))

def dep2html(dep):
	htmlout=open(str(dep)+".html","w")
	htmlout.write("<html><head> </head><body>")
	htmlout.write("<table><thead></thead>")
	file=open(str(dep)+"-villes.csv","r")
	csvreader=csv.DictReader(file)
	for row in csvreader:
		moy_alt=(int(row['alt_min'])+int(row['alt_max']))/2
		s="<tr><td>"+row['nom']+"</td><td>"+row['surf']+"</td><td>"+row['hab 2012']+"</td><td>"+str(moy_alt)+"</td></tr>"
		htmlout.write(s)
	htmlout.write("</tbody></table></body></html>")
	htmlout.close()


