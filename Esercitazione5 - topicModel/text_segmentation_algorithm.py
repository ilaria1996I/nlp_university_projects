

from gensim import corpora
from gensim.models import LsiModel
from nltk.tokenize import RegexpTokenizer
from nltk.stem.porter import PorterStemmer
from nltk.corpus import stopwords



#Fase1 --> elimino le stop word e sucessivamente alle parole rimanenti applico la tecnica dello stemming
def preprocess_data(doc_set):
    tokenizer = RegexpTokenizer(r'\w+')
    stop_word = set(stopwords.words('english'))
    p_stemmer = PorterStemmer()
    texts = []
    for i in doc_set:
        raw = i.lower()
        tokens = tokenizer.tokenize(raw)
        stopped_tokens = [i for i in tokens if not i in stop_word]
        stemmed_tokens = [p_stemmer.stem(i) for i in stopped_tokens]
        texts.append(stemmed_tokens)
    return texts,stop_word

#Iniziamo a preparare il Corpus
def prepare_corpus(doc_clean):
    
    # Ad ogni termine viene assegnato un indice univoco!
    dictionary = corpora.Dictionary(doc_clean)
    
    # Converting list of documents (corpus) into Document Term Matrix using dictionary prepared above.
    doc_term_matrix = [dictionary.doc2bow(doc) for doc in doc_clean]
    
    # generate LDA model
    return dictionary,doc_term_matrix

#usando Gensim crea a LSA model 
def create_gensim_lsa_model(doc_clean,number_of_topics,words):
    dictionary,doc_term_matrix=prepare_corpus(doc_clean)
    
    # generate LSA model
    lsamodel = LsiModel(doc_term_matrix, number_of_topics, dictionary)  
    print(lsamodel.print_topics(number_of_topics, words))
    
    return lsamodel,dictionary,doc_term_matrix
    
# LSA Model
number_of_topics=7
words=10
document_list = open("corpus.txt", encoding="utf8")

#clean_text = restituisce una lista di parole dopo lo stop_word e dopo lo stemming
clean_text,stop_word = preprocess_data(document_list) 

lsamodel,dictionary,doc_term_matrix = create_gensim_lsa_model(clean_text,number_of_topics,words)

