#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 10.05.2015 20:45:48 MSK

import bashmorph

import re
import os
import sys
#import codecs

import time

reword = re.compile('^(.*?)([0-9а-яА-ЯёЁғҡһҙҫңөүәҒҠҺҘҪҢӨҮӘ-]+)(.*?)$')
splSent = re.compile('((["(«])?[А-ЯЁҒҠҺҘҪҢӨҮӘ].+?[^А-ЯЁҒҠҺҘҪҢӨҮӘ](\.|!|\?|$))')


def morph_analysis(dir_path, count, mode, cash, cashFlag):
    lst = os.listdir(dir_path)
    if dir_path.endswith(os.sep):
        pass
    else:
        dir_path += os.sep
    path_arr = dir_path.split(os.sep)
    text_dir = path_arr[-2]
    dir_path_new = dir_path.replace(os.sep + text_dir + os.sep, os.sep + text_dir + '_tagged' + os.sep)
    parsed_files = []
    try:
        os.mkdir(dir_path_new)
    except:
        sys.stdout.write('Directory exists\n')
        parsed_files = os.listdir(dir_path_new)
    i = 1
    for fl in lst:
        if os.path.isfile(dir_path + os.sep + fl):
            diff = count - i
            try:
                sys.stdout.write(str(i) + '. ' + str(diff) + ' left. ' + fl + '\n')
            except:
                sys.stdout.write(str(i) + '. ' + str(diff) + ' left.\n')
            #if fl in parsed_files:
                #i += 1
                #continue
            try:
                cash = file_parse(dir_path, dir_path_new, fl, mode, cash, cashFlag)
                i += 1
            except Exception:
                sys.stdout.write('Failed to parse: ' + fl + ' ' + str(Exception) + '\n')
                i += 1
    i -= 1
    count -= i
    return count, cash


def sent_splitter(line):        # функция должна возвращать массив предложений
    bag_se = splSent.findall(line)
    sent = []
    for sent_tuple in bag_se:
        sent.append(sent_tuple[0])
    return sent


def pars_punct(prepunct, postpunct):
    punct = [prepunct, postpunct]
    for indx, punct_item in enumerate(punct):
        if '<<' in punct_item:
            punct[indx] = punct[indx].replace('<<', '«')
        if '>>' in punct_item:
            punct[indx] = punct[indx].replace('>>', '»')
        if '<' in punct_item:
            punct[indx] = punct[indx].replace('<', '')
        if '>' in punct_item:
            punct[indx] = punct[indx].replace('>', '')
    return punct[0], punct[1]

def line_parse(line, cash, mode, cashFlag):
    sent = sent_splitter(line)
    tagged_line = ''
    for se in sent:
        tokens = se.split()
        if len(tokens) == 0:
            continue
        if mode == 'default':
            tagged_se = []
        elif mode == 'xml':
            tagged_se = ['<se>']
        for token in tokens:
            r = reword.search(token)
            if r:
                prepunct = r.group(1)
                word = r.group(2)
                postpunct = r.group(3)
                prepunct, postpunct = pars_punct(prepunct, postpunct)
                if word in cash:
                    analysis = cash[word]
                else:
                    analysis = bashmorph.parsing(word, mode)
                    if cashFlag == 2:
                        cash[word] = analysis
                if mode == 'default':
                    tagged_se.append(prepunct + word + '{' + analysis + '}' + postpunct)
                elif mode == 'xml':
                    if analysis == 'NUM':
                        analysis = '<ana lex="' + word + '" gr="NUM" trans="' + word + '"></ana>'
                    elif analysis == 'ABBR':
                        analysis = '<ana lex="' + word + '" gr="S" trans="' + word + '"></ana>'
                    elif analysis == 'null':
                        analysis = ''
                    elif '??' in analysis:
                        analysis = '<ana lex="' + word.lower() + '" gr="borrowed"></ana>'
                    tagged_se.append(prepunct + '<w>' + analysis + word + '</w>' + postpunct)
            else:
                tagged_se.append(token)
        if mode == 'default':
            tagged_sent = ' '.join(tagged_se)
            tagged_line += ' ' + tagged_sent
        elif mode == 'xml':
            tagged_se.append('</se>\n')
            tagged_sent = '\n'.join(tagged_se)
            tagged_line += tagged_sent
    return tagged_line, cash


def file_parse(dir_path, dir_path_new, fl, mode, cash, cashFlag):
    f = open(dir_path + fl, 'r', encoding='utf-8')
    if mode == 'xml':
        if fl.endswith('.html'):
            fl = fl.replace('.html', '.xhtml')
        elif fl.endswith('.txt'):
            fl = fl.replace('.txt', '.xhtml')
    fw = open(dir_path_new + fl, 'w', encoding='utf-8')
    if mode == 'xml':
        fw.write('<?xml version="1.0" encoding="utf-8"?>\n<html><head></head>\n<body>\n')
    for line in f:
        tagged_line, cash = line_parse(line, cash, mode, cashFlag)
        if len(tagged_line) > 1:
            fw.write(tagged_line + '\n')
    f.close()
    if mode == 'xml':
        fw.write('</body>\n</html>')
    fw.close()
    return cash


def walk_list(dirs):
    directories_to_go = {}
    count = 0
    for d in dirs:
        for root, directs, files in os.walk(d):
            files_count = len(files)
            if files_count > 0:
                directories_to_go[root] = files_count
    for d in directories_to_go:
        count += directories_to_go[d]
    return directories_to_go.keys(), count


def args_ana(args):
    args = args[1:]
    recurs = 0
    cashFlag = 0
    mode = 'default'
    dirs = []
    for arg in args:
        #arg = arg(sys.stdin)
        if arg.endswith(os.sep):
            arg = arg[:-1]
        if arg[0] == '-':
            if len(arg) == 2:
                if arg[1] == 'r':
                    recurs = 1
                elif arg[1] == 'x':
                    mode = 'xml'
                elif arg[1] == 'j':
                    mode = 'json'
                elif arg[1] == 'c':
                    cashFlag = 1
                elif arg[1] == 'd':
                    cashFlag = 2
                else:
                    dirs.append(arg)
            else:
                dirs.append(arg)
        else:
            dirs.append(arg)
    
    dirs = list(set(dirs))
    
    if recurs == 1:
        dirs, count = walk_list(dirs)
    else:
        count = 0
        for d in dirs:
            for fl in os.listdir(d):
                if os.path.isfile(d + os.sep + fl):
                    count += 1
    return dirs, count, mode, cashFlag


def cash_former(mode):
    import bashcash
    cash = {}
    sys.stdout.write( 'Building cash...\n')
    for word in bashcash.cash:
        cash[word] = bashmorph.parsing(word, mode)
    return cash


def main(argv):
    """Usage:
    $ python wrap.py <keys> <dirs>
    
    (order <dirs> <keys> is also possible)
    
    keys:
    -x returns xml formed files with markup
    -j returns json files 
    -r forces to work with dirs recursievely
    -c big static cash before processing
    -d dinamic cash during processing"""

    if len(argv) == 1:
        sys.stdout.write( main.__doc__ + '\n')

    dirs, count, mode, cashFlag = args_ana(argv)
    if cashFlag == 1:
        cash = cash_former(mode)
    else:
        cash = {}
        
    checkpoint1 = time.time()
    
    for dir_path in dirs:
        if '_tagged' in dir_path:
            continue
        count, cash = morph_analysis(dir_path, count, mode, cash, cashFlag)
    
    checkpoint2 = time.time()
    occ = checkpoint2 - checkpoint1
    
    sys.stdout.write('time: ' + str(occ) + '\n')
    
    return 0

if __name__ == '__main__':
    main(sys.argv)
