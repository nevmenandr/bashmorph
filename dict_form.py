#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 16.10.2019 01:55:40 MSK

import re
import string
import sys
import bashmorph

VOWELS = 'аоуыәөүэеи'
FRONT = 'әөүэеи'
BACK = 'аоуы'
PUNCT = string.punctuation

def supin(base):
    if base[-1] in VOWELS: #and base[-1] != 'у' and base[-1] != 'ү':
        if base[-1] in FRONT:
            return '{}ү'.format(base)
        else:
            return '{}у'.format(base)
    else:
        if re.search('[{}]'.format(BACK.replace('о', '')), base):
            return '{}ыу'.format(base)
        elif 'о' in base:
            return '{}оу'.format(base)
        elif 'ө' in base:
            return '{}өү'.format(base)
        elif re.search('[{}]'.format(FRONT), base):
            return '{}еү'.format(base)
        else:
            return base
             


def main(argv):
    for word in argv[1:]:
        word = word.strip(PUNCT)
        word = word.lower()
        word = word.replace('ё', 'е')
        analysis = bashmorph.kernel_morph(word)
        analysis_list = []
        for ana in analysis:
            if ana['proirity'] == 1 or ana['proirity'] == 2:
                lemma = ana['lemma']
                if ana['pos'] == 'V':
                    lemma = supin(ana['lemma'])
                analysis_list.append(lemma)
        analysis_list = list(set(analysis_list))
        string_ana = '|'.join(analysis_list)
        sys.stdout.write('{}\n'.format(string_ana))

    return 0

if __name__ == '__main__':
    main(sys.argv)

