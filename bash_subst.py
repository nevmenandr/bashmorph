#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 23.12.2015 02:18:11 MSK

import bashdict
import codecs

def main():
    d = bashdict.subs
    f = codecs.open('/home/boris/Work/bash_subst', 'w', 'utf-8')
    for word in sorted(d):
        f.write(word + '\n')
    f.close()
    
    return 0

if __name__ == '__main__':
    main()

# for word in sorted(rhyme, key=rhyme.get, reverse=True):
#    val = rhyme[word]
#
# import rpy2.robjects as robjects
# print robjects.r('c <- c(1, 2, 3)')

