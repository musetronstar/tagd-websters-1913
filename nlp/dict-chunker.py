#!/usr/bin/python3

# from http://www.nltk.org/howto/chunk.html

import sys
import nltk

from nltk.chunk import *
from nltk.chunk.util import *
from nltk.chunk.regexp import *
from nltk import Tree

def score(tok_tree, chunked_text):
    chunkscore = ChunkScore()
    chunkscore.score(tok_tree, chunked_text)

    print("precision: " + str(chunkscore.precision()))
    print("recall: " + str(chunkscore.recall()))
    print("measure: " + str(chunkscore.f_measure()))

    for chunk in sorted(chunkscore.missed()): print(chunk)
    for chunk in chunkscore.incorrect(): print(chunk)


def ccs_chunk_parser():
    #  Chunking uses a special regexp syntax for rules that delimit the
    #  chunks. These rules must be converted to 'regular' regular expressions
    #  before a sentence can be chunked.

    tag_pattern = "<DT>?<JJ>*<NN.*>"
    regexp_pattern = tag_pattern2re_pattern(tag_pattern)
    regexp_pattern
    #'(<(DT)>)?(<(JJ)>)*(<(NN[^\\{\\}<>]*)>)'

    #  Construct some new chunking rules.

    chunk_rule = ChunkRule("<.*>+", "Chunk everything")
    chink_rule = ChinkRule("<VBD|IN|\.>", "Chink on verbs/prepositions")
    split_rule = SplitRule("<DT><NN>", "<DT><NN>", "Split successive determiner/noun pairs")

    #  Create and score a series of chunk parsers, successively more complex.
    tagged_text = "[ The/DT cat/NN ] sat/VBD on/IN [ the/DT mat/NN ] [ the/DT dog/NN ] chewed/VBD ./."
    tok_tree = tagstr2tree(tagged_text)
    flattened_text = tok_tree.flatten()

    parser = RegexpChunkParser([chunk_rule, chink_rule, split_rule], chunk_label='NP')
    chunked_text = parser.parse(flattened_text)
    #chunked_text = chunk_parser.parse(flattened_text, trace=True)
    print(chunked_text)
    score(tok_tree, chunked_text)


#ccs_chunk_parser()

parser = RegexpParser('''
NP: {<DT>? <JJ>* <NN>*} # NP
P: {<IN>}           # Preposition
V: {<V.*>}          # Verb
PP: {<P> <NP>}      # PP -> P NP
VP: {<V> <NP|PP>*}  # VP -> V (NP|PP)*
''')
#print(repr(parser))
#<chunk.RegexpParser with 5 stages>
#print(parser)

def parse_statement(word, pos, s_tokes):
    w_tokes = nltk.word_tokenize(s_tokes) # nltk.tree.Tree
    #print(w_tokes)
    tagged = nltk.pos_tag(w_tokes) # list
    #print(pos + '\t' + str(list(map(lambda x: x[1], tagged[0:3]))))
    #entities = nltk.chunk.ne_chunk(tagged)
    #print(entities)

    result = parser.parse(tagged)
    print(result)
    #for c in result:
    #    print("chunk:")
    #    print(type(c))
    #    print(c)

def parse_text(word, pos, def_str):
    print("# " + word + "\t" + pos + "\t" + def_str)
    for stmt in def_str.split('; '):
        s_tokes = nltk.sent_tokenize(word + ': ' + stmt)
        #print("s_tokes: " + str(s_tokes))
        if (len(s_tokes) > 0):
            parse_statement(word, pos, s_tokes[0])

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
