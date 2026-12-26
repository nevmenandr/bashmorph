#!/usr/bin/env python
# -*- coding: utf-8 -*-

# v.0.7.3.2

# 17.01.2015 12:09:32 MSK

# в этой ветке решено с -ь
# добавлена обработка числительных типа 9-дын
# штуки на -ов, -ова

# переделать словари в списки, где это возможно
# организовать хранение разборов по приоритетам с самого начала

import sys
import re

import bashdict
import affix

special_list = {u'уға' : {1 : {'lemma' : u'ул', 'affix' : [u'ға'], 'pos' : u'SPRO', 'gloss' : [u'DAT'], 'proirity' : 1}}, u'инең' : {1 : {'lemma' : u'и', 'affix' : [u'не', u'ң'], 'pos' : u'V', 'gloss' : [u'PST.DEF', u'2SG'], 'proirity' : 1}}, u'инең' : {1 : {'lemma' : u'и', 'affix' : [u'ы'], 'pos' : u'S', 'gloss' : [u'POSS.3SG/PL'], 'proirity' : 1}}, u'районы' : {1 : {'lemma' : u'район', 'affix' : [u'ы'], 'pos' : u'S', 'gloss' : [u'POSS.3SG/PL'], 'proirity' : 1}}}

dict_pos = {'NUM' : bashdict.num, 'SPRO' : bashdict.spro, 'V' : bashdict.verb, 'S' : bashdict.subs, 'ADJ' : bashdict.adj}

def ana_number(analysis_result):
    if len(analysis_result) == 0:
        return 1
    elif len(analysis_result) > 1:
        number = 1
        while number in analysis_result:
            number += 1
            if number not in analysis_result:
                return number
    else:
        return 2

def how_many_symbols(gram):
    lengths = []
    for aff in gram:
        lengths.append(len(aff))
        list(set(lengths)).sort(reverse=True)
    return lengths

def result_pos_check(pos_result, analysis_result, pos, limit):
    not_match = {'proirity2' : [], 'proirity3' : [], 'proirity4' : []}
    match = 0
    added = []
    for hypotes_ana in pos_result:
        if limit != '':
            if limit not in hypotes_ana['gloss']:
                continue
        if hypotes_ana['gloss'] in added:
                continue
        if hypotes_ana['match'] == 1:
            if any(len(aff) == 1 for aff in hypotes_ana['affix']):
                added.append(hypotes_ana['gloss'])
                not_match['proirity2'].append(hypotes_ana)
            else:
                added.append(hypotes_ana['gloss'])
                analysis_result[ana_number(analysis_result)] = {'lemma' : hypotes_ana['stem'], 'trans' : hypotes_ana['trans'], 'affix' : hypotes_ana['affix'], 'pos' : pos, 'gloss' : hypotes_ana['gloss'], 'proirity' : 1}
                match = 1
        else:
            if len(hypotes_ana['stem']) > 2:
                added.append(hypotes_ana['gloss'])
                not_match['proirity4'].append(hypotes_ana)
            if len(hypotes_ana['affix']) == 1:
                added.append(hypotes_ana['gloss'])
                not_match['proirity3'].append(hypotes_ana)
            else:
                if any(len(aff) == 1 for aff in hypotes_ana['affix']):
                    added.append(hypotes_ana['gloss'])
                    not_match['proirity4'].append(hypotes_ana)
                else:
                    added.append(hypotes_ana['gloss'])
                    not_match['proirity2'].append(hypotes_ana)
        if match == 0:
            if len(not_match['proirity2']) > 0:
                for hypotes_ana in not_match['proirity2']:
                    analysis_result[ana_number(analysis_result)] = {'lemma' : hypotes_ana['stem'], 'trans' : hypotes_ana['trans'], 'affix' : hypotes_ana['affix'], 'pos' : pos, 'gloss' : hypotes_ana['gloss'], 'proirity' : 2}
            elif len(not_match['proirity3']) > 0:
                for hypotes_ana in not_match['proirity3']:
                    analysis_result[ana_number(analysis_result)] = {'lemma' : hypotes_ana['stem'], 'trans' : hypotes_ana['trans'], 'affix' : hypotes_ana['affix'], 'pos' : pos, 'gloss' : hypotes_ana['gloss'], 'proirity' : 3}
            elif len(not_match['proirity4']) > 0:
                for hypotes_ana in not_match['proirity4']:
                    analysis_result[ana_number(analysis_result)] = {'lemma' : hypotes_ana['stem'], 'trans' : hypotes_ana['trans'], 'affix' : hypotes_ana['affix'], 'pos' : pos, 'gloss' : hypotes_ana['gloss'], 'proirity' : 4}
    return analysis_result

def variation_stem(hypotes_stem, dict_area):            # проверять гласные справа и слева от чередования
    d_morphonology = {u'ғ' : u'ҡ', u'г' : u'к', u'б' : u'п', u'д' : u'т'}
    if hypotes_stem[-1:] in d_morphonology:
        hypotes_stem_temp = hypotes_stem[:-1] + d_morphonology[hypotes_stem[-1:]]
        if hypotes_stem_temp in dict_area:
            matched = 1
            trans = dict_area[hypotes_stem_temp]
            hypotes_stem = hypotes_stem_temp
        else:
            matched = 0
            trans = u''
    else:
        matched = 0
        trans = u''
    return matched, trans, hypotes_stem

def deriv(hypotes_stem):
    if hypotes_stem in dict_pos['ADJ']:
        matched = 1
        trans = dict_pos['ADJ'][hypotes_stem]
    else:
        matched = 0
        trans = u''
    return matched, trans

def affix_ana(word, seq_gram, analysis_result, pos, limit = ''):
    stem_check = {1 : {'stem' : word, 'affix' : [], 'gloss' : [], 'match' : 0, 'trans' : u''}}
    pos_result = []
    for gram in seq_gram:
        for num in how_many_symbols(gram):
            for stem_item in stem_check:
                stem = stem_check[stem_item]['stem']
                if len(stem) > num:
                    hypotes_affix = stem[-num:]
                    if len(stem_check[stem_item]['affix']) > 0:        
                        if hypotes_affix == stem_check[stem_item]['affix'][0]:         # запрет на контактный повтор алломорфов
                            continue
                    hypotes_stem = stem[:-num]
                    if hypotes_affix in gram:
                        gloss = gram[hypotes_affix]                           
                        if gloss == u'DERIV.ABSTR' or gloss == u'DERIV.AGENS':
                            matched, trans = deriv(hypotes_stem)                        
                        elif hypotes_stem in dict_pos[pos]:
                            matched = 1
                            trans = dict_pos[pos][hypotes_stem] 
                        elif hypotes_stem[-1:] == u'ғ' or hypotes_stem[-1:] == u'г' or hypotes_stem[-1:] == u'б' or hypotes_stem[-1:] == u'д':
                            matched, trans, hypotes_stem = variation_stem(hypotes_stem, dict_pos[pos])
                        elif hypotes_stem[-2:] == u'ов' and pos == 'S':
                            matched = 1
                            trans = hypotes_stem.capitalize()
                        elif pos == 'S' and hypotes_stem + u'ь' in dict_pos[pos]:
                            matched = 1
                            trans = dict_pos[pos][hypotes_stem + u'ь'] 
                        else:
                            matched = 0
                            trans = u''
                        if matched == 0 and pos != 'S' and pos != 'V':
                            continue
                        affix_chain = stem_check[stem_item]['affix']
                        new_affix_chain = [hypotes_affix]
                        new_affix_chain.extend(affix_chain)
                        new_gloss_chain = [gloss]
                        gloss_chain = stem_check[stem_item]['gloss']
                        new_gloss_chain.extend(gloss_chain)
                        pos_result.append({'stem' : hypotes_stem, 'affix' : new_affix_chain, 'gloss' : new_gloss_chain, 'match' : matched, 'trans' : trans})
        for anal in pos_result:
            stem_check[ana_number(analysis_result)] = anal
    fl_match = 0
    for hypotes_ana in pos_result:
        if hypotes_ana['match'] == 1:
            fl_match = 1
    return result_pos_check(pos_result, analysis_result, pos, limit)

def kernel_morph(word):
    analysis_result = {}
    if word in special_list:
        analysis_result = special_list[word]
    else:
        
        # проверка по словарю служебных слов
        
        if word in bashdict.post:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'pos' : u'POST', 'proirity' : 1}
        if word in bashdict.part:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'pos' : u'PART', 'proirity' : 1}
        if word in bashdict.intj:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'pos' : u'INTJ', 'proirity' : 1}
        if word in bashdict.conj:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'pos' : u'CONJ', 'proirity' : 1}
            
        # проверка, равна ли форма основе
        
        if len(word) > 2:
            if word[-2:] == u'ов':
                analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : word.capitalize(), 'affix' : [u'Ø'], 'pos' : u'S', 'gloss' : [u'NOM', u'SG'], 'proirity' : 1}
        if len(word) > 3:
            if word[-3:] == u'ова':
                analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : word.capitalize(), 'affix' : [u'Ø'], 'pos' : u'S', 'gloss' : [u'NOM', u'SG'], 'proirity' : 1}
        if word in bashdict.subs:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : bashdict.subs[word], 'affix' : [u'Ø'], 'pos' : u'S', 'gloss' : [u'NOM', u'SG'], 'proirity' : 1}
        if word in bashdict.spro:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : bashdict.spro[word], 'affix' : [u'Ø'], 'pos' : u'SPRO', 'gloss' : [u'NOM', u'SG'], 'proirity' : 1}
        if word in bashdict.num:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : bashdict.num[word], 'affix' : [u'Ø'], 'pos' : u'NUM', 'gloss' : [u'NOM', u'SG'], 'proirity' : 1}
        if word in bashdict.adj:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : bashdict.adj[word], 'affix' : [u'Ø'], 'pos' : u'ADJ', 'gloss' : [u'NOM', u'SG'], 'proirity' : 1}
        if word in bashdict.verb:
            analysis_result[ana_number(analysis_result)] = {'lemma' : word, 'trans' : bashdict.verb[word], 'affix' : [u'Ø'], 'pos' : u'V', 'gloss' : [u'IMP'], 'proirity' : 1}
            
        # анализ аффиксальных форм
        
        # имя
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.casus, affix.assimilation, affix.imp_possessive, affix.possessive, affix.pluralis, affix.subst_derivation, affix.subst_derivation_agens]
        
        # второй посессив и второе число!
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'S')
        
        # местоимение
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.assimilation, affix.imp_possessive, affix.casus, affix.possessive, affix.pluralis]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'SPRO')
        
        # числительное
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.imp_possessive, affix.casus, affix.possessive, affix.assimilation, affix.pluralis, affix.distinctive, affix.distinctive, affix.approx, affix.ordinality, affix.collective, affix.divis]
        
        # ordinal or collective or divis!
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'NUM')
        
        # прилагательное
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.imp_possessive, affix.casus, affix.possessive, affix.pluralis, affix.compar]
        
        # превосходная степень superlative SUPL, уменьшительная степень
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'ADJ')
        
        # глагол
        # деепричастие (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.compar, affix.gerund, affix.gerund, affix.acyclic, affix.negation, affix.genus, affix.genus, affix.genus]

        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'GER')

        # изъявительное наклонение (V)
        # настоящее время, прошедшее определённое (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.person, affix.person, affix.tense_pres, affix.negation, affix.genus, affix.genus, affix.genus, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V')
        
        # прошедшее неопределённое (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.assimilation, affix.pluralis, affix.imp_possessive, affix.casus, affix.possessive, affix.pluralis, affix.tense_pst_indf, affix.negation, affix.genus, affix.genus, affix.genus, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'PST.INDF')
        
        # будущее неопределённое (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.person, affix.assimilation, affix.tense_fut_indf, affix.negation, affix.genus, affix.genus, affix.genus, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'FUT.INDF')
        
        # будущее определённое (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.person, affix.tense_fut_def, affix.genus, affix.genus, affix.genus, affix.negation, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'FUT.DEF')
        
        # условное наклонение (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.pluralis, affix.possessive, affix.mood, affix.negation, affix.genus, affix.genus, affix.genus]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'COND')
        
        # желательное наклонение
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.person, affix.mood, affix.genus, affix.genus, affix.genus]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V')
        
        # инфинитив (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.infinitive, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'INF')
        
        # имя действия (V)
        
        set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.casus, affix.pluralis, affix.supin, affix.genus, affix.genus, affix.genus, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'SUP')
        
        # просьба (V)
        
        set_gram = [affix.clit_request, affix.pluralis, affix.person, affix.acyclic]
        
        analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'clit.REQUEST')
        
    analysis = analysis_check(analysis_result)
        
    return analysis

def analysis_check(analysis_result):
    analysis_collection = {'proirity1' : [], 'proirity2' : [], 'proirity3' : [], 'proirity4' : []}
    for item_ana in analysis_result:
        if analysis_result[item_ana]['proirity'] == 1:
            analysis_collection['proirity1'].append(analysis_result[item_ana])
        if analysis_result[item_ana]['proirity'] == 2:
            analysis_collection['proirity2'].append(analysis_result[item_ana])
        if analysis_result[item_ana]['proirity'] == 3:
            analysis_collection['proirity3'].append(analysis_result[item_ana])
        if analysis_result[item_ana]['proirity'] == 4:
            analysis_collection['proirity4'].append(analysis_result[item_ana])
    
    if len(analysis_collection['proirity1']) > 0:
        approved_analysis = analysis_collection['proirity1']
    elif len(analysis_collection['proirity2']) > 0:
        if len(analysis_collection['proirity2']) > 1:
            fl_matched = []
            for ana in analysis_collection['proirity2']:
                if 'trans' in ana:
                    if ana['trans'] != '':
                        fl_matched.append(ana)
            if len(fl_matched) > 0:
                approved_analysis = fl_matched
            else:
                approved_analysis = analysis_collection['proirity2']
        else:
            approved_analysis = analysis_collection['proirity2']
    elif len(analysis_collection['proirity3']) > 0:
        approved_analysis = analysis_collection['proirity3']
    elif len(analysis_collection['proirity4']) > 0:
        approved_analysis = analysis_collection['proirity4']
    else:
        approved_analysis = []
    return approved_analysis

def string_from_analysis(analysis):
    analysis_list = []
    for ana in analysis:
        if ana['proirity'] != 1 and ana['proirity'] != 2:
            ana['lemma'] = ana['lemma'] + u'?'
            ana['trans'] = u'?'
        elif ana['proirity'] == 2 and 'trans' not in ana:
            ana['lemma'] = ana['lemma'] + u'?'
            ana['trans'] = u'?'
        string = ana['lemma']
        if 'affix' not in ana:
            ana['affix'] = []
            ana['gloss'] = []
        if len(ana['affix']) > 0:
            string += u'+' + u'+'.join(ana['affix'])
            string_gloss = u'=' + u','.join(ana['gloss'])
        else:
            string_gloss = u''
        if 'trans' in ana:
            string += u'="' + ana['trans'] + u'"='
        else:
            string += u'='
        string += ana['pos'] + string_gloss
        analysis_list.append(string)
    analysis_list = list(set(analysis_list))
    string_ana = u'|'.join(analysis_list)
    return string_ana

def parsing(word):
    if len(word) == 0:
        string_analysis = u'null'
    elif u'--' in word:
        string_analysis = u'null'
    elif re.search(u'[a-zA-Z]', word):
        string_analysis = u'latin'
    elif re.search(u'[0-9]', word):
        if re.search(u'[0-9]+-[а-яА-ЯёЁғҡһҙҫңөүәҒҠҺҘҪҢӨҮӘ]+', word):
            word_adopted = re.sub(u'[0-9]+?-', u'NNN', word)
            r_num = re.search(u'([0-9]+?)-', word)
            if r_num:
                word = r_num.group(1)
            analysis = kernel_morph(word_adopted)
            string_analysis = string_from_analysis(analysis)
            string_analysis = string_analysis.replace(u'NNN', word)
        else:
            string_analysis = u'NUM'
    elif len(word) == 1:
        string_analysis = u'ABBR'
    else:
        word = word.lower()
        word = word.replace(u'ё', u'е')
        word = word.replace(u'ѳ', u'ө')
        if word[0] == u'-':
            word = word[1:]
        if word[-1] == u'-':
            word = word[:-1]
        analysis = kernel_morph(word)
        string_analysis = string_from_analysis(analysis)
        if string_analysis == u'':
            string_analysis = word + u'??'
    return string_analysis
    
def main(argv):
    for word in argv[1:]:
        word = word.decode(sys.stdin.encoding)
        analysis = parsing(word)
        print word + u'{' + analysis + u'}'
    return 0

if __name__ == '__main__':
    main(sys.argv)
