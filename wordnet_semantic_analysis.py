from distutils.log import error
from nltk.corpus import wordnet
from nltk.wsd import lesk
import nltk
from pattern.text.en import singularize
import wikipedia
import string
import re
from random import *
import bs4
import sys
import requests
from geotext import GeoText
import random
import string

#syns = wordnet.synsets('apple')[0]
#syns.hypernyms()[0].hypernyms()[0]

def takePageWiki(categoria):
    wordText = list()
    res = requests.get(f'https://en.wikipedia.org/wiki/{categoria}' )
    res.raise_for_status()
    wiki = bs4.BeautifulSoup(res.text,"html.parser")
    
    for i in wiki.select('p'):
        w = str(i)
        w = w.replace('<p>','')
        w = w.replace('</p>','')
        w = w.replace('<a>','')
        w = w.replace('</a>','')
        w = w.replace('\n','')
        words = w.replace('=',' ').replace('#',' ').replace(';',' ').replace(',',' ').replace('/',' ').replace('\'',' ').replace('<',' ').replace('>',' ').split()
        wordText.extend(words)
    return wordText
    
def takeSynset(categoria):
    wordText = takePageWiki(categoria)
    lista2 = list()
    lista3 = list()
    for i in wordText:
        try:
            syns = wordnet.synsets(i)[0]
            root = syns.hypernyms()[0].hypernyms()[0]
            lista2.append(root)
            lista3.append(i)
        except:
            pass
    return lista2, lista3
def takeWordWithLetter(categoria,lettera):
    if categoria == "country" or categoria == "city":
        wordText = takePageWiki(categoria)
        for i in wordText:
            try:
                places = GeoText(i)
                cityP = places.cities
                if len(cityP)>0 and cityP[0].lower().startswith(lettera):
                    return cityP[0].lower()
            except:
                pass
    else:
        lista2, lista3 = takeSynset(categoria)
        for i in range(len(lista2)):
            a = str(lista2[i]).split('\'')[1].split('.')[0]
            if categoria == a and lista3[i].lower().startswith(lettera):
                return singularize(lista3[i].lower())
    return "No "+ categoria + " found"

categoriaLista = ['fruit','color','animal','city','country']
categoriaScelta = random.randint(0, len(categoriaLista)-1)
letter = random.choice(string.ascii_letters)
cont = random.randint(2, 10)
print("Ripeterò il gioco " + str(cont) + " volte!")
while(cont>0):
    categoriaScelta = random.randint(0, len(categoriaLista)-1) #pesco una categoria dalla lista
    letter = random.choice(string.ascii_letters) #pesco una lattera
    categoriaTrovato = takeWordWithLetter(categoriaLista[categoriaScelta],letter)
    if not categoriaTrovato.startswith("No"):
        print("categoria cercato è: " + categoriaLista[categoriaScelta].upper() + 
            " che inizia con la lettera "+letter.upper() +" risultato "+ categoriaTrovato.upper())
        cont -=1