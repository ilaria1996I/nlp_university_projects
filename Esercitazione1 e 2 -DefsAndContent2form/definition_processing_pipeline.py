from textwrap import wrap
from time import sleep
from matplotlib.pyplot import close
import xlrd
import openpyxl
from decimal import *
from nltk.corpus import wordnet,stopwords
import operator



def read_file_word_stop():
    #si può decidere di utilizzare o la riga sotto (riga 14) oppure leggere il file stop word
    #word_stop = stopwords.words('english')

    word_stop = list()
    with open('stop_words.txt', 'r') as file:
        for l in file:
            word_stop.append(l.rstrip("\n"))
    return word_stop
def deleteWord (stringDirty,word_stop):
    a = stringDirty
    words = stringDirty.split()
    lunghezzaDefinizione = len (words)
    for i in word_stop:
        if i in words:
            a = words.remove(i)
    if a == None:
        a = ""
    return a,lunghezzaDefinizione
def read_file_definizioni():
    word_stop = read_file_word_stop()
    lunghezzaDelleDefinizioni = list()
    definizioni = list()
    workbook = xlrd.open_workbook("definizioni.xlsx")
    wookbook2 = openpyxl.load_workbook("definizioni.xlsx")
    worksheet = workbook.sheet_by_index(0)
    worksheet2 = wookbook2.active

    firstWord = True
    for i in range(1, 5):
        firstWord = True
        stringClean = ""
        for j in range(0, worksheet2.max_column):
            stringaFileLower = (worksheet.cell_value(i, j).lower())
            if (firstWord):
                stringClean, lunghezza = deleteWord (stringaFileLower,word_stop)
                firstWord = False
            elif stringClean.endswith("\t"):
                a,lunghezza = deleteWord (stringaFileLower,word_stop)
                stringClean = stringClean + str(a)
            else:
                a,lunghezza = deleteWord (stringaFileLower,word_stop)
                stringClean = stringClean + '\t' + str(a)
            if lunghezza != 0:
                lunghezzaDelleDefinizioni.append(lunghezza)
        
        words = stringClean.split()
        deleteWordRepeated = " ".join(sorted(set(words), key=words.index))
        definizioni.append(deleteWordRepeated)
        
    return definizioni,lunghezzaDelleDefinizioni
def calculateScore(listaParole,listaDefinizioniRimanentiPerTermine,lunghezzaDelleDefinizioni):
    print("Calcoliamo lo score:")
    
    scoreList = list()
    for parolaCorrente in range(len(listaParole)):
        if lunghezzaDelleDefinizioni[parolaCorrente]>0:
            scoreList.append((len(listaDefinizioniRimanentiPerTermine[parolaCorrente]) / lunghezzaDelleDefinizioni[parolaCorrente])/100)
        else:
            scoreList.append(0)
    
    for i in range(len(listaDefinizioniRimanentiPerTermine)):
        if (scoreList[i]> 0):
            print(listaParole[i].upper()+ " " +listaDefinizioniRimanentiPerTermine[i] + " " + str(Decimal(scoreList[i]).quantize(Decimal('.001'), rounding=ROUND_DOWN)))
        else:
            print(listaParole[i].upper()+ " " +listaDefinizioniRimanentiPerTermine[i] + "0")   
def cleanWord(definizioniCleanAfterStopWord):
    listaToReturn = list()
    for i in definizioniCleanAfterStopWord:
        deleteP = i.replace('.', '')
        deleteV = deleteP.replace(',', '')
        paroleDellaDefinizione = deleteV.split()

        #parole non presenti in listaParole
        strin = ""
        for l in paroleDellaDefinizione:
            if l not in listaParole:
                strin = strin + " " +l
        listaToReturn.append(strin)
    return listaToReturn

#inizio prima parte -Defs
listaParole = ["emotion", "person", "revenge", "brick"]
definizioniCleanAfterStopWord,lunghezzaDelleDefinizioni = read_file_definizioni()
listaDefinizioniRimanentiPerTermine = cleanWord(definizioniCleanAfterStopWord)
calculateScore(listaParole,listaDefinizioniRimanentiPerTermine,lunghezzaDelleDefinizioni)


#inizio seconda parte -- Content2form --

def saveInMaps(dict,stringa):
    if stringa not in dict:
        dict[stringa] = 1
    else:
        dict[stringa] +=1
    return dict

nParola = -1
for parola in listaDefinizioniRimanentiPerTermine:
    nParola = nParola+1 
    print("Il miglior Synset per la parola " + listaParole[nParola] + " è: ")
    dizionario = dict()
    
    listaParolePerTermine = parola.split()
    for i in listaParolePerTermine:
        strinList = wordnet.synsets(i)
        for i in strinList:
            for k in i.hypernyms():
                dizionario = saveInMaps(dizionario,k)
        

    ditionaryOrd = dict( sorted(dizionario.items(), key=operator.itemgetter(1),reverse=True)[:1])
    if len(ditionaryOrd) != 0:
        for keys,values in ditionaryOrd.items():
            print(keys, values)
    else:
        print("Nessun valore trovato! ")

    print()
    print()