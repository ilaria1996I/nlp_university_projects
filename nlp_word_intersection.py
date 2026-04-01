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
import operator
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

def takePageWiki(oggetto):
    wordText = list()
    res = requests.get(f'https://en.wikipedia.org/wiki/{oggetto}' )
    res.raise_for_status()
    wiki = bs4.BeautifulSoup(res.text,"html.parser")

    for i in wiki.select('p'):
        w = str(i)
        w = w.replace('<p>','')
        w = w.replace('</p>','')
        w = w.replace('<a>','')
        w = w.replace('</a>','')
        w = w.replace('\n','')
        w = w.replace('[','')
        w = w.replace(']','')
        w = w.replace('(','')
        w = w.replace(')','')
        words = w.replace('=',' ').replace('href',' ').replace('#',' ').replace(';',' ').replace(',',' ').replace('/',' ').replace('\'',' ').replace('<',' ').replace('>',' ').split()
        wordText.extend(words)
    return wordText

def algoritmo(list5Word):
    stop_words = set(stopwords.words('english'))
    listaCentrale = list()

    for i in list5Word:
        word_tokens = takePageWiki(i)

        filtered_sentence = [w for w in word_tokens if not w.lower() in stop_words]

        filtered_sentence = []

        for w in word_tokens:
            if w not in stop_words and not w.isdigit():
                a = w.translate(str.maketrans('', '', string.punctuation))
                filtered_sentence.append(a)
        listaCentrale.append(filtered_sentence)

    SetPulita = set(listaCentrale[0]) & set(listaCentrale[1]) & set(listaCentrale[2]) & set(listaCentrale[3]) & set(listaCentrale[4])
    ListaParoleInComune = list(SetPulita)
     
    
    s0 = wordnet.synsets(list5Word[0])[0]
    s1 = wordnet.synsets(list5Word[1])[0]
    s2 = wordnet.synsets(list5Word[2])[0]
    s3 = wordnet.synsets(list5Word[3])[0]
    s4 = wordnet.synsets(list5Word[4])[0]
    
    
    min_numberMax = 0
    parolaMax = ""
    while (True):
        for l in ListaParoleInComune:
            try:
                syn2 = wordnet.synsets(l)[0]
                numbers = [s0.wup_similarity(syn2), s1.wup_similarity(syn2), s2.wup_similarity(syn2),
                            s3.wup_similarity(syn2), s4.wup_similarity(syn2)]
                min_number = min(numbers)
                if min_number > min_numberMax:
                    min_numberMax = min_number
                    x = str(syn2).split(".")
                    y = x[0].split("'")
                    parolaMax = y[1]
            except:
                pass
        
        if min_numberMax>0:
            return parolaMax,min_numberMax
        else:
            return "Non trovo nulla in comune con le parole che mi hai dato!",0

list5Word = ["shelter", "wood", "brick", "home", "igloo"] 
#list5Word = ["Poor","homeless","friend","Economics","Friar"]
#list5Word = ["dog", "cat", "lion", "rabbit", "hamster"] 



stri,percentuale = algoritmo(list5Word)
print(stri)
if  not stri.startswith("Le parole che mi"):
    print("Con una percentuale minima di " + str(percentuale))

