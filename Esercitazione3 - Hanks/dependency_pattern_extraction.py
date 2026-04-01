
from nltk.wsd import lesk
import spacy
from collections import Counter


def read_file(link):
    lista = list()
    with open(link, 'r', encoding="utf-8") as file:
        for l in file:
            lista.append(l.rstrip("\n"))
    return lista

def search_dobj(sentence, verb, word):
    for token in sentence:
        if token.head.text == verb and token.dep_ == 'dobj' and len(word) < 2 and token.text != '\n  ' and token.text != '\n':
            dep2 = token.text, token.tag_, token.head.text, token.dep_
            return dep2

def extract_word():
    pharseText = read_file('buy_corpus.txt')
    verb_forms = ['buy', 'buying']
    nlp = spacy.load('en_core_web_sm')
    patterns = list()
    for sentence in pharseText:
        parse = nlp(sentence)
        patterns = token(parse,verb_forms,patterns)
    return patterns

def token(parse,verb_forms,patterns):
    word = list()
    for token in parse:
        
        if token.head.text in verb_forms and token.dep_ == 'nsubj' and len(word) < 2:
            dep1 = token.text, token.tag_, token.head.text, token.dep_
            word.append(dep1)
            dep2 = search_dobj(parse, token.head.text, word)
            if dep2:
                word.append(dep2)

        
        if len(word) == 2:
            word.append(parse)
            patterns.append(word)
    return patterns
def takeSensCorrente(word):
    a = word[0]
    b = word[1]
    
    s1 = lesk(word[2], a[0], 'n')
    s2 = lesk(word[2], b[0], 'n')
    print(word[2], a[0])
    return s1,s2

def take_super_sense(parole_estratte):
    super_sense = list()
    for word in parole_estratte:
        s1, s2 = takeSensCorrente(word) #prende i sense e li applica lesk tra sogg e la frase
        if s1 and s2:
            super_sense.append((s1._lexname.split('.')[1], s2._lexname.split('.')[1]))
    return super_sense

def clusters():
    clusters = list()
    for key, count in patterns_counter.items():
        cluster = (key, (count / len(super_sense)* 100))
        clusters.append(cluster)
    return sorted(clusters, key=lambda x: x[1], reverse=True)

def printResult():
    print('Cluster')
    for cluster in clusters():
        print(str(cluster))


super_sense = take_super_sense(extract_word())
patterns_counter = dict(Counter(super_sense))
printResult()



