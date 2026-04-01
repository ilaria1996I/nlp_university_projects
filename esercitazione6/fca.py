from nltk.wsd import lesk
from concepts import Context
from collections import Counter
from regex import W
import os
os.environ["PATH"] += os.pathsep + 'C:\Program Files\Graphviz'

w = Context.fromfile('concepts.csv', frmat='csv')
print(w)
#stampa il grafo stampa il file Lattice.gv 
w.lattice.graphviz(view=True) 

#esempio1
print(w.intension(['italia', 'francia']))

#esempio2
print(w.extension(['statura>180', 'CapelliColoreScuro']))#grecia unico che ha entrambi
