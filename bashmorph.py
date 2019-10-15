#!/usr/bin/env python
# -*- coding: utf-8 -*-

# 28.08.2015 07:39:32 MSK

# todo:
# не ищется -ма- в ҡамасауламай
# Шулай
# супин типа Һорауы 'спрашивать' может вести себя как S: Һорауығыҙҙы, 
# һорауҙарыбыҙға, һораулыҡтар, Һорауымды; барыу 'посещать': барыуыбыҙҙың вроде, сделано?

# миллиардтарҙың ? вроде, сделано?


# борон-борон https://mail.google.com/mail/u/0/#starred/139c8d1c1b608fe8
# как-то описать кластеры согласных на конце основы, чтобы в күрерге
# как-то понижались разборы типа күрерг?+е=
# второй посессив и второе число
# превосходная степень superlative SUPL, уменьшительная степень
# златоус, поезтар

import string
import sys
import re

import bashdict
import affix

__version__ = "0.7.5"

PUNCT = string.punctuation

special_list = {'уға': {1: {'lemma': 'ул', 'affix': ['ға'], 'pos': 'SPRO', 'trans': 'он', 'gloss': ['DAT'], 'proirity': 1}},
    'инең': {1: {'lemma': 'и', 'affix': ['не', 'ң'], 'pos': 'V', 'trans': 'случаться', 'gloss': ['PST.DEF', '2SG'], 'proirity': 1}},
    'районы': {1: {'lemma': 'район', 'affix': ['ы'], 'pos': 'S', 'trans': 'район', 'gloss': ['POSS.3SG/PL'], 'proirity': 1}},
    'ҡыҙы': {1: {'lemma': 'ҡыҙ', 'affix': ['ы'], 'pos': 'S', 'trans': 'девушка', 'gloss': ['POSS.3SG/PL'], 'proirity': 1}}}

dict_pos = {'NUM': bashdict.num, 'SPRO': bashdict.spro, 'V': bashdict.verb, 'S': bashdict.subs, 'ADJ': bashdict.adj}


def ana_number(analysis_result):
    '''функция высчитывает число для ключа словаря,
    в котором хранятся разборы'''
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
    '''функция считает, сколько символов в аффиксах проверяемой
    категории и выдает их в обратном порядке'''
    lengths = []
    for aff in gram:
        lengths.append(len(aff))
    lengths = list(set(lengths))
    lengths.sort(reverse=True)
    return lengths


def result_pos_check(pos_result, analysis_result, pos, limit):
    '''проверяет разборы по одной части речи'''
    not_match = {'proirity2': [], 'proirity3': [], 'proirity4': []}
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
                analysis_result[ana_number(analysis_result)] = {'lemma': hypotes_ana['stem'], 'trans': hypotes_ana['trans'], 'affix': hypotes_ana['affix'], 'pos': pos, 'gloss': hypotes_ana['gloss'], 'proirity': 1}
                match = 1
        else:
            if pos != 'S' and pos != 'V':
                continue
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
                    analysis_result[ana_number(analysis_result)] = {'lemma': hypotes_ana['stem'], 'trans': hypotes_ana['trans'], 'affix': hypotes_ana['affix'], 'pos': pos, 'gloss': hypotes_ana['gloss'], 'proirity': 2}
            elif len(not_match['proirity3']) > 0:
                for hypotes_ana in not_match['proirity3']:
                    analysis_result[ana_number(analysis_result)] = {'lemma': hypotes_ana['stem'], 'trans': hypotes_ana['trans'], 'affix': hypotes_ana['affix'], 'pos': pos, 'gloss': hypotes_ana['gloss'], 'proirity': 3}
            elif len(not_match['proirity4']) > 0:
                for hypotes_ana in not_match['proirity4']:
                    analysis_result[ana_number(analysis_result)] = {'lemma': hypotes_ana['stem'], 'trans': hypotes_ana['trans'], 'affix': hypotes_ana['affix'], 'pos': pos, 'gloss': hypotes_ana['gloss'], 'proirity': 4}
    return analysis_result


def variation_stem(hypotes_stem, dict_area):            # проверять гласные справа и слева от чередования
    '''проверяет основу на морфонологическую вариативность'''

    d_morphonology = {'ғ': 'ҡ', 'г': 'к', 'б': 'п', 'д': 'т'}
    if hypotes_stem[-1:] in d_morphonology:
        hypotes_stem_temp = hypotes_stem[:-1] + d_morphonology[hypotes_stem[-1:]]
        if hypotes_stem_temp in dict_area:
            matched = 1
            trans = dict_area[hypotes_stem_temp]
            hypotes_stem = hypotes_stem_temp
        else:
            matched = 0
            trans = ''
    else:
        matched = 0
        trans = ''
    return matched, trans, hypotes_stem


def deriv_abstr(hypotes_stem):
    '''проверяет основу в словаре прилагательных и существительных
    в случае, если парсеру попался словообразовательный аффикс'''
    if hypotes_stem in dict_pos['ADJ']:
        matched = 1
        trans = dict_pos['ADJ'][hypotes_stem]
    elif hypotes_stem in dict_pos['S']:
        matched = 1
        trans = dict_pos['S'][hypotes_stem]
    else:
        matched = 0
        trans = ''
    return matched, trans


def deriv_agen(hypotes_stem):
    '''проверяет основу в словаре глаголов в случае, если парсеру
    попался словообразовательный аффикс'''
    if hypotes_stem in dict_pos['V']:
        matched = 1
        trans = dict_pos['V'][hypotes_stem]
    elif hypotes_stem in dict_pos['S']:
        matched = 1
        trans = dict_pos['S'][hypotes_stem]
    else:
        matched = 0
        trans = ''
    return matched, trans


def stem_morph_check(stem_check, stem_item, stem_indexes, pos_result, num, gram, dict_pos, pos):
    stem = stem_check[stem_item]['stem']
    if len(stem) > num:
        hypotes_affix = stem[-num:]
        if len(stem_check[stem_item]['affix']) > 0 and hypotes_affix == stem_check[stem_item]['affix'][0]:   # запрет на контактный повтор алломорфов
            return stem_check, stem_indexes, pos_result
        else:
            hypotes_stem = stem[:-num]
            if hypotes_affix in gram:
                gloss = gram[hypotes_affix]
                if gloss == 'DERIV.ABSTR':
                    matched, trans = deriv_abstr(hypotes_stem)
                elif gloss == 'DERIV.AGENS':
                    matched, trans = deriv_agen(hypotes_stem)
                elif hypotes_stem in dict_pos[pos]:
                    matched = 1
                    trans = dict_pos[pos][hypotes_stem]
                elif hypotes_stem[-1:] == 'ғ' or hypotes_stem[-1:] == 'г' or hypotes_stem[-1:] == 'б' or hypotes_stem[-1:] == 'д':
                    matched, trans, hypotes_stem = variation_stem(hypotes_stem, dict_pos[pos])
                elif hypotes_stem[-2:] == 'ов' and pos == 'S':
                    matched = 1
                    trans = hypotes_stem.capitalize()
                elif hypotes_stem[-2:] == 'ова' and pos == 'S':
                    matched = 1
                    trans = hypotes_stem.capitalize()
                elif hypotes_stem[-2:] == 'ев' and pos == 'S':
                    matched = 1
                    trans = hypotes_stem.capitalize()
                elif hypotes_stem[-2:] == 'ева' and pos == 'S':
                    matched = 1
                    trans = hypotes_stem.capitalize()
                elif pos == 'S' and hypotes_stem + 'ь' in dict_pos[pos]:
                    matched = 1
                    trans = dict_pos[pos][hypotes_stem + 'ь']
                else:
                    matched = 0
                    trans = ''
                affix_chain = stem_check[stem_item]['affix']
                new_affix_chain = [hypotes_affix]
                new_affix_chain.extend(affix_chain)
                new_gloss_chain = [gloss]
                gloss_chain = stem_check[stem_item]['gloss']
                new_gloss_chain.extend(gloss_chain)
                
                anal = {'stem': hypotes_stem, 'affix': new_affix_chain, 'gloss': new_gloss_chain, 'match': matched, 'trans': trans}
                indx = ana_number(stem_check)
                stem_check[indx] = anal
                stem_indexes.append(indx)
                
                pos_result.append(anal)
    return stem_check, stem_indexes, pos_result

def affix_ana(word, seq_gram, analysis_result, pos, limit = ''):
    '''центральная функция модуля, разбирает строку на аффиксы
    и стеммы, проверяет их по словарю и формирует список гипотез'''
    stem_check = {1: {'stem': word, 'affix': [], 'gloss': [], 'match': 0}}
    pos_result = []
    for gram in seq_gram:
        stem_indexes = list(stem_check.keys())
        for num in how_many_symbols(gram):
            for stem_item in stem_indexes:
                stem_check, stem_indexes, pos_result = stem_morph_check(stem_check, stem_item, stem_indexes, pos_result, num, gram, dict_pos, pos)
    return result_pos_check(pos_result, analysis_result, pos, limit)


def grammatical_word_check(word, analysis_result):
    '''проверка по словарю служебных слов'''

    if word in bashdict.post:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'pos': 'POST', 'proirity': 1}
    if word in bashdict.part:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'pos': 'PART', 'proirity': 1}
    if word in bashdict.intj:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'pos': 'INTJ', 'proirity': 1}
    if word in bashdict.conj:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'pos': 'CONJ', 'proirity': 1}
    return analysis_result


def basis_word_check(word, analysis_result):
    '''проверка, равна ли форма основе'''

    if len(word) > 2:
        if word[-2:] == 'ов':
            analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': word.capitalize(), 'affix': ['Ø'], 'pos': 'S', 'gloss': ['NOM', 'SG'], 'proirity': 1}
        elif word[-2:] == 'ев':
            analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': word.capitalize(), 'affix': ['Ø'], 'pos': 'S', 'gloss': ['NOM', 'SG'], 'proirity': 1}
    if len(word) > 3:
        if word[-3:] == 'ова':
            analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': word.capitalize(), 'affix': ['Ø'], 'pos': 'S', 'gloss': ['NOM', 'SG'], 'proirity': 1}
        if word[-3:] == 'ева':
            analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': word.capitalize(), 'affix': ['Ø'], 'pos': 'S', 'gloss': ['NOM', 'SG'], 'proirity': 1}
    if word in bashdict.subs:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': bashdict.subs[word], 'affix': ['Ø'], 'pos': 'S', 'gloss': ['NOM', 'SG'], 'proirity': 1}
    if word in bashdict.spro:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': bashdict.spro[word], 'affix': ['Ø'], 'pos': 'SPRO', 'gloss': ['NOM', 'SG'], 'proirity': 1}
    if word in bashdict.num:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': bashdict.num[word], 'affix': ['Ø'], 'pos': 'NUM', 'gloss': ['NOM', 'SG'], 'proirity': 1}
    if word in bashdict.adj:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': bashdict.adj[word], 'affix': ['Ø'], 'pos': 'ADJ', 'gloss': ['NOM', 'SG'], 'proirity': 1}
    if word in bashdict.verb:
        analysis_result[ana_number(analysis_result)] = {'lemma': word, 'trans': bashdict.verb[word], 'affix': ['Ø'], 'pos': 'V', 'gloss': ['IMP'], 'proirity': 1}
    return analysis_result


def affix_forms_check(word, analysis_result):
    '''анализ аффиксальных форм'''

    # имя

    set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.casus, affix.assimilation, affix.imp_possessive, affix.possessive, affix.pluralis, affix.subst_derivation]

    # второй посессив и второе число!

    analysis_result = affix_ana(word, set_gram, analysis_result, 'S')

    # местоимение

    set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.assimilation, affix.casus, affix.imp_possessive, affix.possessive, affix.pluralis]

    analysis_result = affix_ana(word, set_gram, analysis_result, 'SPRO')

    # числительное

    set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.imp_possessive, affix.casus, affix.assimilation, affix.imp_possessive, affix.possessive, affix.pluralis, affix.distinctive, affix.distinctive, affix.approx, affix.ordinality, affix.collective, affix.divis]

    # ordinal or collective or divis!

    analysis_result = affix_ana(word, set_gram, analysis_result, 'NUM')

    # прилагательное

    set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.imp_possessive, affix.casus, affix.possessive, affix.pluralis, affix.compar]

    # превосходная степень superlative SUPL, уменьшительная степень!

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

    set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.person, affix.assimilation, affix.tense_fut_indf, affix.genus, affix.genus, affix.genus, affix.acyclic]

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

    set_gram = [affix.clit_uncertainty, affix.clit_undefinit, affix.clit_interrogative, affix.predicative, affix.casus, affix.assimilation, affix.imp_possessive, affix.possessive, affix.pluralis, affix.supin, affix.genus, affix.genus, affix.genus, affix.acyclic]

    analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'SUP')

    # просьба (V)

    set_gram = [affix.clit_request, affix.pluralis, affix.person, affix.acyclic]

    analysis_result = affix_ana(word, set_gram, analysis_result, 'V', limit = 'clit.REQUEST')

    return analysis_result


def kernel_morph(word):
    '''поступившее слово отправляется на проверку'''
    analysis_result = {}
    if word in special_list:
        analysis_result = special_list[word]
    elif word[-2:] == 'ых' or word[-1:] == 'и':
        analysis_result = grammatical_word_check(word, analysis_result)
        analysis_result = basis_word_check(word, analysis_result)
        if len(analysis_result) == 0:
            analysis_result[1] = {'lemma': word, 'pos': 'BOR', 'proirity': 1}
    else:
        analysis_result = grammatical_word_check(word, analysis_result)
        analysis_result = basis_word_check(word, analysis_result)

        # анализ аффиксальных форм

        analysis_result = affix_forms_check(word, analysis_result)

    analysis = analysis_check(analysis_result)

    return analysis


def analysis_check(analysis_result):
    analysis_collection = {'proirity1': [], 'proirity2': [], 'proirity3': [], 'proirity4': []}
    for item_ana in analysis_result:
        if analysis_result[item_ana]['proirity'] == 1:
            analysis_collection['proirity1'].append(analysis_result[item_ana])
        elif analysis_result[item_ana]['proirity'] == 2:
            analysis_collection['proirity2'].append(analysis_result[item_ana])
        elif analysis_result[item_ana]['proirity'] == 3:
            analysis_collection['proirity3'].append(analysis_result[item_ana])
        elif analysis_result[item_ana]['proirity'] == 4:
            analysis_collection['proirity4'].append(analysis_result[item_ana])
        else:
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


def string_from_analysis(analysis, mode):
    '''формируется строка итогов анализа для отправки во внешний мир'''
    analysis_list = []
    for ana in analysis:
        if ana['proirity'] != 1 and ana['proirity'] != 2:
            ana['lemma'] = ana['lemma'] + '?'
            ana['trans'] = '?'
        elif ana['proirity'] == 2:
            if 'trans' not in ana or ana['trans'] == '':
                ana['lemma'] = ana['lemma'] + '?'
                ana['trans'] = '?'
        if mode == 'default':
            string_lemma = ana['lemma']
        elif mode == 'xml':
            string_lemma = '<ana lex="' + ana['lemma'] + '" '

        if 'affix' not in ana:
            ana['affix'] = []
            ana['gloss'] = []

        if len(ana['affix']) > 0:
            if mode == 'default':
                string_lemma += '+' + '+'.join(ana['affix'])
                string_gloss = '=' + ','.join(ana['gloss'])
            elif mode == 'xml':
                string_lemma += 'morph="' + ','.join(ana['affix']) + '" '
                string_gloss = ','.join(ana['gloss'])
                string_gloss = string_gloss.lower()
        else:
            string_gloss = ''
        if 'trans' in ana:
            if mode == 'default':
                string_lemma += '="' + ana['trans'] + '"='
            elif mode == 'xml':
                ana['trans'] = ana['trans'].replace('║', ',')
                trans_string = 'trans="' + ana['trans'] + '"'
        else:
            if mode == 'default':
                string_lemma += '='
            elif mode == 'xml':
                trans_string = 'trans=""'
        if mode == 'default':
            string_lemma += ana['pos'] + string_gloss
        elif mode == 'xml':
            string_lemma += 'gr="' + ana['pos']
            if len(string_gloss) > 0:
                string_lemma += ',' + string_gloss + '" '
            else:
                string_lemma += '" '
        if mode == 'xml':
            string_lemma += trans_string + '></ana>'
        analysis_list.append(string_lemma)
    analysis_list = list(set(analysis_list))
    if mode == 'default':
        string_ana = '|'.join(analysis_list)
    elif mode == 'xml':
        string_ana = ''.join(analysis_list)
    return string_ana


def parsing(word, mode = 'default'):
    '''проверка и чистка слова до анализа, возврат результатов
    анализа, можно использовать, вызывая из другого модуля'''
    if len(word) == 0:
        string_analysis = 'null'
    elif '--' in word:
        string_analysis = 'null'
    elif re.search('[a-zA-Z]', word):
        string_analysis = 'latin'
    elif re.search('[0-9]', word):
        if re.search('[0-9]+-[а-яА-ЯёЁғҡһҙҫңөүәҒҠҺҘҪҢӨҮӘ]+', word):
            word_adopted = re.sub('[0-9]+?-', 'NNN', word)
            r_num = re.search('([0-9]+?)-', word)
            if r_num:
                word = r_num.group(1)
            analysis = kernel_morph(word_adopted)
            string_analysis = string_from_analysis(analysis, mode)
            string_analysis = string_analysis.replace('NNN', word)
        else:
            string_analysis = 'NUM'
    elif len(word) == 1:
        if word == '-':
            string_analysis = 'null'
        else:
            string_analysis = 'ABBR'
    else:
        word = word.lower()
        word = word.replace('ё', 'е')
        word = word.replace('ѳ', 'ө')
        if word[0] == '-':
            word = word[1:]
        if word[-1] == '-':
            word = word[:-1]
        analysis = kernel_morph(word)
        string_analysis = string_from_analysis(analysis, mode)
        if string_analysis == '':
            string_analysis = word + '??'
    return string_analysis


def main(argv):
    '''
    Usage:
    Give bashmorph a word for analysing as an argument like this:

    $ python bashmorph.py башҡорттарҙа
    '''

    if len(argv) == 1:
        sys.stdout.write(main.__doc__ + '\n')

    for word in argv[1:]:
        #word = word.decode(sys.stdin.encoding)
        word = word.strip(PUNCT)
        analysis = parsing(word)
        sys.stdout.write(word + '{' + analysis + '}\n')
    return 0


if __name__ == '__main__':
    main(sys.argv)
