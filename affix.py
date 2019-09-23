#!/usr/bin/env python
# -*- coding: utf-8 -*-

approx = {
    'лаған': 'APRX', 
    'ләгән': 'APRX', 
    'ләп': 'APRX', 
    'лап': 'APRX'
}
predicative = {
    'мон': 'PRED.1SG', 
    'мын': 'PRED.1SG', 
    'һегеҙ': 'PRED.2PL', 
    'һығыҙ': 'PRED.2PL', 
    'һөң': 'PRED.2SG', 
    'мөн': 'PRED.1SG', 
    'һең': 'PRED.2SG', 
    'һоң': 'PRED.2SG', 
    'һың': 'PRED.2SG', 
    'боҙ': 'PRED.1PL', 
    'һоғоҙ': 'PRED.2PL', 
    'беҙ': 'PRED.1PL', 
    'быҙ': 'PRED.1PL', 
    'бөҙ': 'PRED.1PL', 
    'һөгөҙ': 'PRED.2PL', 
    'мен': 'PRED.1SG'
}
clit_uncertainty = {
    'сө': 'clit.UNCERT', 
    'сы': 'clit.UNCERT', 
    'се': 'clit.UNCERT', 
    'со': 'clit.UNCERT'
}
clit_undefinit = {
    'ҙыр': 'clit.UNDEF', 
    'тыр': 'clit.UNDEF', 
    'дор': 'clit.UNDEF', 
    'дыр': 'clit.UNDEF', 
    'ҙор': 'clit.UNDEF', 
    'тор': 'clit.UNDEF', 
    'лыр': 'clit.UNDEF', 
    'төр': 'clit.UNDEF', 
    'лер': 'clit.UNDEF', 
    'лөр': 'clit.UNDEF', 
    'лор': 'clit.UNDEF', 
    'дер': 'clit.UNDEF', 
    'ҙер': 'clit.UNDEF', 
    'тер': 'clit.UNDEF', 
    'дөр': 'clit.UNDEF', 
    'ҙөр': 'clit.UNDEF'
}
possessive = {
    'ың': 'POSS.2SG', 
    'ом': 'POSS.1SG', 
    'он': 'POSS.3SG', 
    'гөҙ': 'POSS.2PL', 
    'ғыҙ': 'POSS.2PL', 
    'егеҙ': 'POSS.2PL', 
    'ғоҙ': 'POSS.2PL', 
    #'ләре': 'POSS3PL', 
    'һө': 'POSS.3SG', 
    'оң': 'POSS.2SG', 
    'боҙ': 'POSS.1PL', 
    'ын': 'POSS.3SG', 
    'ым': 'POSS.1SG', 
    'ебеҙ': 'POSS.1PL', 
    'ң': 'POSS.2SG', 
    'беҙ': 'POSS.1PL', 
    'ыбыҙ': 'POSS.1PL', 
    #'ҙары': 'POSS3PL', 
    'е': 'POSS.3SG/PL', 
    #'тары': 'POSS3PL', 
    'һы': 'POSS.3SG', 
    'бөҙ': 'POSS.1PL', 
    'м': 'POSS.1SG', 
    'о': 'POSS.3SG/PL', 
    'обоҙ': 'POSS.1PL', 
    'өн': 'POSS.3SG', 
    'өм': 'POSS.1SG', 
    'һе': 'POSS.3SG', 
    #'ҙәре': 'POSS3PL', 
    'ы': 'POSS.3SG/PL', 
    'һо': 'POSS.3SG', 
    #'дәре': 'POSS3PL', 
    #'лары': 'POSS3PL', 
    'быҙ': 'POSS.1PL', 
    'ығыҙ': 'POSS.2PL', 
    'өң': 'POSS.2SG', 
    'геҙ': 'POSS.2PL', 
    'ен': 'POSS.3SG', 
    'ем': 'POSS.1SG', 
    #'дары': 'POSS3PL', 
    'ө': 'POSS.3SG/PL', 
    #'тәре': 'POSS3PL', 
    'өбөҙ': 'POSS.1PL', 
    'ең': 'POSS.2SG'
}
subst_derivation_agens = {
    'өүсө': 'DERIV.AGENS', 
    'ыусы': 'DERIV.AGENS',
    'еүсе': 'DERIV.AGENS', 
    'оусо': 'DERIV.AGENS'
    #'сы': 'DERIV.AGENS'
}

tense_fut_indf = {
    #'ҫ': 'FUT.INDF', 
    'р': 'FUT.INDF', 
    'ыр': 'FUT.INDF', 
    'маҫ': 'NEG.FUT.INDF', 
    'мәҫ': 'NEG.FUT.INDF', 
    'ор': 'FUT.INDF', 
    'өр': 'FUT.INDF', 
    'ер': 'FUT.INDF'
}
mood = {
    'һа': 'COND', 
    'һе': 'OPT', 
    'һә': 'COND', 
    'һо': 'OPT', 
    'маҡ': 'DESI', 
    'ғы': 'OPT', 
    'мәксе': 'DESI', 
    'ге': 'OPT', 
    'һы': 'OPT', 
    'ке': 'OPT', 
    'һө': 'OPT', 
    'маҡсы': 'DESI', 
    'ҡы': 'OPT', 
    'мәк': 'DESI'
}
compar = {
    'өрәк': 'COMP', 
    'рәк': 'COMP', 
    'ерәк': 'COMP', 
    'раҡ': 'COMP', 
    'ыраҡ': 'COMP', 
    'ораҡ': 'COMP'
}
distinctive = {
    'ыһы': 'DIST', 
    'һе': 'DIST', 
    'өһө': 'DIST', 
    'һы': 'DIST', 
    'еһе': 'DIST', 
    'һө': 'DIST'
}
casus = {
    'гә': 'DAT', 
    'нан': 'ABL', 
    'дәге': 'LOC', 
    'ҙөң': 'GEN', 
    'ҙән': 'ABL', 
    #'нда': 'LOC', 
    'ты': 'ACC', 
    'ҡа': 'DAT', 
    'дә': 'LOC', 
    'ла': 'LOC', 
    'ның': 'GEN', 
    'ҙең': 'GEN', 
    'дең': 'GEN', 
    'нө': 'ACC', 
    'тә': 'LOC', 
    #'ндә': 'LOC', 
    'до': 'ACC', 
    'тән': 'ABL', 
    'һыҙ': 'ABE', 
    'дән': 'ABL', 
    'лә': 'LOC', 
    'де': 'ACC', 
    'нә': 'DAT', 
    'тө': 'ACC', 
    'да': 'LOC', 
    'а': 'DAT', 
    'нән': 'ABL', 
    #'ан': 'ABL', 
    'ҙо': 'ACC', 
    'тең': 'GEN', 
    'дан': 'ABL', 
    'ноң': 'GEN', 
    'ҙе': 'ACC', 
    'ны': 'ACC', 
    'дөң': 'GEN', 
    'не': 'ACC', 
    'ҙө': 'ACC', 
    'ҙы': 'ACC', 
    'но': 'ACC', 
    'на': 'DAT', 
    'доң': 'GEN', 
    'тың': 'GEN', 
    'тоң': 'GEN', 
    'дағы': 'LOC', 
    'ға': 'DAT', 
    'ҙан': 'ABL', 
    'ҙә': 'LOC', 
    'һөҙ': 'ABE', 
    'ды': 'ACC', 
    'һеҙ': 'ABE', 
    'ҙа': 'LOC', 
    'ә': 'DAT', 
    'тан': 'ABL', 
    'то': 'ACC', 
    'ҙың': 'GEN', 
    'һоҙ': 'ABE', 
    'дың': 'GEN', 
    'нең': 'GEN', 
    'н': 'ACC', 
    'ендә': 'LOC', 
    'төң': 'GEN', 
    #'ән': 'ABL', 
    'өндә': 'LOC', 
    'те': 'ACC', 
    'ңә': 'DAT', 
    'та': 'LOC', 
    'кә': 'DAT', 
    'дө': 'ACC', 
    'ында': 'LOC', 
    'нөң': 'GEN', 
    'ҙоң': 'GEN'
}
gerund = {
    'йенсә': 'GER', 
    'оп': 'GER', 
    'мәйенсә': 'GER', 
    'гәнсе': 'GER', 
    'ғансы': 'GER', 
    'ып': 'GER', 
    'енсә': 'GER', 
    'ҡансы': 'GER', 
    'кәнсә': 'GER', 
    'майынса': 'GER', 
    'ҡас': 'GER', 
    'п': 'GER', 
    'гәс': 'GER', 
    'өп': 'GER', 
    'ынса': 'GER', 
    'ҡанса': 'GER', 
    'ғас': 'GER', 
    'еп': 'GER', 
    'кәс': 'GER', 
    'кәнсе': 'GER', 
    'ғанса': 'GER', 
    'мәйсә': 'GER', 
    'майса': 'GER', 
    'йынса': 'GER'
}
negation = {
    #'мәҫ': 'NEG.FUT.INDF', 
    #'маҫ': 'NEG.FUT.INDF', 
    'ма': 'NEG', 
    'мә': 'NEG'
}
divis = {
    'шәр': 'DIVIS', 
    'өшәр': 'DIVIS', 
    'ышар': 'DIVIS', 
    'әр': 'DIVIS', 
    'ешәр': 'DIVIS', 
    'ар': 'DIVIS', 
    'шар': 'DIVIS'
}
tense_pres = {
    'до': 'PST.DEF', 
    'ҙө': 'PST.DEF', 
    'ҙы': 'PST.DEF', 
    'й': 'PRES', 
    'те': 'PST.DEF', 
    'не': 'PST.DEF', 
    'нө': 'PST.DEF', 
    'де': 'PST.DEF', 
    'тө': 'PST.DEF', 
    'я': 'PRES', 
    'ты': 'PST.DEF', 
    'а': 'PRES', 
    'но': 'PST.DEF', 
    'ды': 'PST.DEF', 
    'дө': 'PST.DEF', 
    'ә': 'PRES', 
    'ҙо': 'PST.DEF', 
    'то': 'PST.DEF', 
    'ҙе': 'PST.DEF', 
    'ны': 'PST.DEF'
}
infinitive = {
    'ргә': 'INF', 
    'ырға': 'INF', 
    'рға': 'INF', 
    'орға': 'INF', 
    'ергә': 'INF', 
    'өргә': 'INF'
}
supin = {
    'ыу': 'SUP', 
    'у': 'SUP', 
    'ү': 'SUP', 
    'еү': 'SUP', 
    'өү': 'SUP', 
    'оу': 'SUP'
}
subst_derivation = {
    'лыҡ': 'DERIV.ABSTR', 
    'лоҡ': 'DERIV.ABSTR', 
    'лөк': 'DERIV.ABSTR', 
    'лек': 'DERIV.ABSTR', 
    'лөг': 'DERIV.ABSTR', 
    'лег': 'DERIV.ABSTR', 
    'лоғ': 'DERIV.ABSTR', 
    'лығ': 'DERIV.ABSTR',
    'өүсө': 'DERIV.AGENS', 
    'ыусы': 'DERIV.AGENS',
    'еүсе': 'DERIV.AGENS', 
    'оусо': 'DERIV.AGENS',
#    'сө': 'DERIV.AGENS', 
    'сы': 'DERIV.AGENS',
    'се': 'DERIV.AGENS', 
#    'со': 'DERIV.AGENS'
}
tense_fut_def = {
    'ясаҡ': 'FUT.DEF', 
    'әсәк': 'FUT.DEF', 
    'асаҡ': 'FUT.DEF', 
    'йәсәк': 'FUT.DEF'
}
assimilation = {
    'ләй': 'ASSIM', 
    'тәй': 'ASSIM', 
    'ҙай': 'ASSIM', 
    'ҙәй': 'ASSIM', 
    'дәй': 'ASSIM', 
    'тай': 'ASSIM', 
    'лай': 'ASSIM', 
    'дай': 'ASSIM'
}
acyclic = {
    'гелә': 'ACYCL', 
    'келә': 'ACYCL', 
    'ыштыр': 'ACYCL', 
    'штыр': 'ACYCL', 
    'ғыла': 'ACYCL', 
    'штер': 'ACYCL', 
    'ҡыла': 'ACYCL', 
    'ештер': 'ACYCL'
}
imp_possessive = {
    'дәге': 'IPOSS', 
    'ләге': 'IPOSS', 
    'ноҡо': 'IPOSS', 
    'теке': 'IPOSS', 
    'тыҡы': 'IPOSS', 
    'тоҡо': 'IPOSS', 
    'ҙыҡы': 'IPOSS', 
    'доҡо': 'IPOSS', 
    'ныҡы': 'IPOSS', 
    'ҙеке': 'IPOSS', 
    'ҙөкө': 'IPOSS', 
    'ҙәге': 'IPOSS', 
    'ҙоҡо': 'IPOSS', 
    'дөкө': 'IPOSS', 
    'неке': 'IPOSS', 
    'төкө': 'IPOSS', 
    'дағы': 'IPOSS', 
    'нөкө': 'IPOSS', 
    'дыҡы': 'IPOSS', 
    #'ғы': 'IPOSS', 
    'ҙағы': 'IPOSS', 
    'деке': 'IPOSS', 
    #'ге': 'IPOSS', 
    'лағы': 'IPOSS'
}
collective = {
    'ау': 'COL', 
    'әү': 'COL'
}
tense_pst_indf = {
    'кән': 'PST.INDF', 
    'ған': 'PST.INDF', 
    'гән': 'PST.INDF', 
    'ҡан': 'PST.INDF'
}
pluralis = {
    'лар': 'PL', 
    'тар': 'PL', 
    'дар': 'PL', 
    'нәр': 'dial.PL', 
    'дәр': 'PL', 
    'ҙар': 'PL', 
    'ҙәр': 'PL', 
    'нар': 'dial.PL', 
    'ләр': 'PL', 
    'тәр': 'PL'
}
clit_interrogative = {
    'мо': 'clit.INTERROG', 
    'микән': 'clit.INTERROG', 
    'ме': 'clit.INTERROG', 
    'мы': 'clit.INTERROG', 
    'мө': 'clit.INTERROG'
}
person = {
    'ҡ': '1PL', 
    'ем': '1SG', 
    'ләр': '3PL', 
    'мын': '1SG', 
    'һегеҙ': '2PL', 
    'беҙ': '1PL', 
    'ғыҙ': '2PL', 
    'ҙар': '3PL', 
    'һең': '2SG', 
    'быҙ': '1PL', 
    'һың': '2SG', 
    'м': '1SG', 
    'һын': '3SG', 
    'һығыҙ': '2PL', 
    'һен': '3SG', 
    'һон': '3SG', 
    'ҙәр': '3PL', 
    'к': '1PL', 
    'лар': '3PL', 
    'мен': '1SG', 
    'ым': '1SG'
}
ordinality = {
    'ынсы': 'ORD', 
    'енсе': 'ORD', 
    'нсы': 'ORD', 
    'нсе': 'ORD', 
    'өнсө': 'ORD'
}
clit_request = {
    'сө': 'clit.REQUEST', 
    'сы': 'clit.REQUEST', 
    'һана': 'clit.REQUEST', 
    'һәнә': 'clit.REQUEST', 
    'се': 'clit.REQUEST', 
    'со': 'clit.REQUEST'
}
genus = {
    'ол': 'PASS', 
    'он': 'PASS', 
    'дыр': 'CAUS', 
    'гер': 'CAUS', 
    'ҙыр': 'CAUS', 
    'еш': 'RECP', 
    #'н': 'REFL', 
    'ыл': 'PASS', 
    'ын': 'PASS', 
    'тыр': 'CAUS', 
    'өш': 'RECP', 
    'л': 'PASS', 
    'н': 'REFL/PASS', 
    'өл': 'PASS', 
    'т': 'CAUS', 
    'өн': 'PASS', 
    'ш': 'RECP', 
    'кер': 'CAUS', 
    'ғыр': 'CAUS', 
    'тер': 'CAUS', 
    'ен': 'PASS', 
    'ел': 'PASS', 
    'ыш': 'RECP', 
    'ош': 'RECP', 
    'дер': 'CAUS', 
    'ҙер': 'CAUS', 
    'ҡыр': 'CAUS'
}

def main():
    for aff in sorted(predicative):
        print (aff)
    return 0

if __name__ == '__main__':
    main()
