#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 12.09.2015 02:06:10 MSK

class Records:
    def __init__(self, ana_collection):
        matched = 0
        trans = u''
        hypotes_stem = u''
        new_affix_chain = [] 
        new_gloss_chain = [] 
    
    def match_inst(self, mvalue):
        matched = mvalue
        
    def trans_issue(self, tstring):
        trans = tstring
        
    def stem_issue(self, ststring):
        hypotes_stem = ststring


def main():
    for x in range(11):
        d = Records()
        d.match_inst = 1
    
    return 0

if __name__ == '__main__':
    main()

# for word in sorted(rhyme, key=rhyme.get, reverse=True):
#    val = rhyme[word]
#
# import rpy2.robjects as robjects
# print robjects.r('c <- c(1, 2, 3)')

