#!/usr/bin/python3

import sys
import nltk

#sentence = "The crisis in today's health care system is deeply rooted in the interwoven history of modern medicine and corporate capitalism. The major groups and forces that shaped the medical system sowed the seeds of the crisis we now face. The medical profession and other medical interest groups each tried to make medicine serve their own narrow economic and social interests. Foundations and other corporate class institutions insisted that medicine serve (he needs of \"their\" corporate capitalist society. The dialectic of their common efforts and their clashes, and the economic and political forces set in motion by their actions, shaped the system as it grew. Out of this history emerged a medical system that poorly serves society's health needs."

pattern = "NP: {<DT>?<JJ>*<NN>}" # NP chunk
patterns = """
NP:
    {<DT|PP\$>?<JJ>*<NN>}
    {<NNP>+}
    {<NN>+}
"""
chunker = nltk.RegexpParser(patterns)

def parse_sentence(word, pos, s_tokes):
    print("# " + word + "\t " + pos + "\t" + s_tokes)
    w_tokes = nltk.word_tokenize(s_tokes) # nltk.tree.Tree
    #print(w_tokes)
    tagged = nltk.pos_tag(w_tokes) # list
    print(pos + '\t' + str(list(map(lambda x: x[1], tagged[0:3]))))
    #entities = nltk.chunk.ne_chunk(tagged)
    #print(entities)

    #result = chunker.parse(tagged)
    #print(result)
    #for c in result:
    #    print("chunk:")
    #    print(type(c))
    #    print(c)

def parse_text(word, pos, def_str):
    s_tokes = nltk.sent_tokenize(def_str)
    print("s_tokes: " + str(s_tokes))
    if (len(s_tokes) > 0):
        parse_sentence(word, pos, s_tokes[0])
# get training and testing data
#from nltk.corpus import conll2000
#test_sents = conll2000.chunked_sents('test.txt', chunk_types=['NP'])
#train_sents = conll2000.chunked_sents('train.txt', chunk_types=['NP'])

#from code_classifier_chunker import UnigramChunker
#unigram_chunker = UnigramChunker(train_sents)
#print(unigram_chunker.evaluate(test_sents))
import csv

#print(sys.argv)
with open(sys.argv[1]) as fd:
    rd = csv.reader(fd, delimiter="\t", quotechar='"')
    for row in rd:
        # word, pos.: definition
        #def_str = row[0] + ' is ' + row[2]
        word = row[0]
        pos = row[1]
        def_str = row[2]
        #print(def_str)
        parse_text(word, pos, def_str)
