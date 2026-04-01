from nltk.corpus import stopwords
from random import randint
import string 
import operator



def read_file(link):
    lista = list()
    with open(link, 'r', encoding="utf-8") as file:
        for l in file:
            lista.append(l.rstrip("\n"))
    return lista

def cleanString(value):
    stop_words = set(stopwords.words('english'))
    str1 = ""
    splittar = value.split(" ")
    for ff in splittar:
        if ff.lower() not in stop_words:
            str1 +=" " + ff.lower()
    return str1
    
def deletePunt(aa):
    a_list = list()
    textClean = list()
    for value in aa:
        a_list.append(cleanString(value))
    
    for s in a_list:
        out = s.translate(str.maketrans('', '', string.punctuation))
        textClean.append(out)
    return textClean

def string_count(string,my_dict):
    my_string = string.lower().split()
    for item in my_string:
        if item in my_dict:
            my_dict[item] += 1
        else:
            my_dict[item] = 1
    return my_dict

def word_count(textClean):
    my_dict = {}
    for string in textClean:
        my_dict = string_count(string,my_dict)
    return my_dict
    
def tagliF(n_cuts, max_value):
    lista = []
    while len(lista) < n_cuts-1:
        numero = randint(0, max_value-1)
        if numero not in lista:
            lista.append(numero)
    return sorted(lista)

def algoritmo(n_cuts):
    scoreBestP = 0
    taglioBestP = list()
    tagli_lista = tagliF(n_cuts, len(textClean)) #scegli dei tagli random
    tagli_lista.insert(0, 0)
    scoreCorrente = 0
    for i in range(len(tagli_lista)-1):
        start = tagli_lista[i]
        end = tagli_lista[i+1]
        
        #conto quante parole ci sono all'interno di questo taglio e li metto in un dizionario
        scoreCorrenteDic = word_count(textClean[start:end])
        
        #prendo le occorrenze della parola più frequente
        ditionaryOrd = dict( sorted(scoreCorrenteDic.items(), key=operator.itemgetter(1),reverse=True)[:1])
        
        try:
            scoreCorrente += list(ditionaryOrd.values())[0]

        except:
            pass
        
        if scoreCorrente > scoreBestP:
            scoreBestP = scoreCorrente
            taglioBestP  = tagli_lista
    return scoreBestP, taglioBestP


file_text = read_file("corpora.txt")
textClean = deletePunt(file_text)

n_cuts = 4
scoreBEST = 0
tagliBEST = list()
for i in range(20000):
    scoreBestP, taglioBestP = algoritmo(n_cuts)
    if scoreBestP > scoreBEST:
        scoreBEST = scoreBestP
        tagliBEST  = taglioBestP

print("Il miglior taglio è: " + str(tagliBEST) + " con un punteggio di " +str(scoreBEST))






