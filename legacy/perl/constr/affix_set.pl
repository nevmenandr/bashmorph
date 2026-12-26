
# clit_uncertainty
# clit_undefinit
# clit_interrogative
# clit_request
# predicative
# possessive
# imp_possessive
# casus
# pluralis
# subst_derivation
# subst_derivation_agens
# assimilation
# distinctive
# ordinality
# collective
# approx
# divis
# compar
# acyclic
# gerund
# genus
# negation
# person
# tense_pres 	
# tense_pst_indf 
# tense_fut_indf 
# tense_fut_def 
# mood
# infinitive
# supin


%clit_uncertainty = (			# клитика неуверенного предположения.
'сы' => 'clit.UNCERT',
'се' => 'clit.UNCERT',
'со' => 'clit.UNCERT',
'сө' => 'clit.UNCERT',
);

%clit_undefinit = (			# клитика предположительности
'тыр' => 'clit.UNDEF',
'тер' => 'clit.UNDEF',
'тор' => 'clit.UNDEF',
'төр' => 'clit.UNDEF',
'дыр' => 'clit.UNDEF',
'дер' => 'clit.UNDEF',
'дор' => 'clit.UNDEF',
'дөр' => 'clit.UNDEF',
'ҙыр' => 'clit.UNDEF',
'ҙер' => 'clit.UNDEF',
'ҙор' => 'clit.UNDEF',
'ҙөр' => 'clit.UNDEF',
'лыр' => 'clit.UNDEF',
'лер' => 'clit.UNDEF',
'лор' => 'clit.UNDEF',
'лөр' => 'clit.UNDEF',
);

%clit_interrogative = (			# клитика вопроса
'мы' => 'clit.INTERROG',
'ме' => 'clit.INTERROG',
'мо' => 'clit.INTERROG',
'мө' => 'clit.INTERROG',
'микән' => 'clit.INTERROG',
);

%clit_request = (			# клитика просьбы, присоединяется только к императиву
'сы' => 'clit.REQUEST',
'се' => 'clit.REQUEST',
'со' => 'clit.REQUEST',
'сө' => 'clit.REQUEST',
'һана' => 'clit.REQUEST',
'һәнә' => 'clit.REQUEST',
);

%predicative = (			# сказуемость
'мын' => 'PRED.1SG',
'мен' => 'PRED.1SG',
'мон' => 'PRED.1SG',
'мөн' => 'PRED.1SG', 
'һың' => 'PRED.2SG',
'һең' => 'PRED.2SG',
'һоң' => 'PRED.2SG',
'һөң' => 'PRED.2SG', 
'быҙ' => 'PRED.1PL',
'беҙ' => 'PRED.1PL',
'боҙ' => 'PRED.1PL',
'бөҙ' => 'PRED.1PL', 
'һығыҙ' => 'PRED.2PL', 
'һегеҙ' => 'PRED.2PL', 
'һоғоҙ' => 'PRED.2PL', 
'һөгөҙ' => 'PRED.2PL', 
);

%possessive = (			# принадлежность 
'м' => 'POSS.1SG',
'ң' => 'POSS.2SG',
'ы' => 'POSS.3SG/PL',
'е' => 'POSS.3SG/PL',
'о' => 'POSS.3SG/PL',
'ө' => 'POSS.3SG/PL',
'һы' => 'POSS.3SG',
'һе' => 'POSS.3SG',
'һо' => 'POSS.3SG',
'һө' => 'POSS.3SG',
'ым' => 'POSS.1SG',
'ем' => 'POSS.1SG',
'ың' => 'POSS.2SG',
'ең' => 'POSS.2SG',
'ом' => 'POSS.1SG',
'өм' => 'POSS.1SG',
'оң' => 'POSS.2SG',
'өң' => 'POSS.2SG',
'өн' => 'POSS.3SG',
'он' => 'POSS.3SG',
'ен' => 'POSS.3SG',
'ын' => 'POSS.3SG',
'быҙ' => 'POSS.1PL',
'беҙ' => 'POSS.1PL',
'боҙ' => 'POSS.1PL',
'бөҙ' => 'POSS.1PL',
'ғыҙ' => 'POSS.2PL',
'геҙ' => 'POSS.2PL',
'ғоҙ' => 'POSS.2PL',
'гөҙ' => 'POSS.2PL',
#'лары' => 'POSS,3PL',
#'ләре' => 'POSS,3PL',
'ыбыҙ' => 'POSS.1PL',
'ебеҙ' => 'POSS.1PL',
'обоҙ' => 'POSS.1PL',
'өбөҙ' => 'POSS.1PL',
'ығыҙ' => 'POSS.2PL',
'егеҙ' => 'POSS.2PL',
#'тары' => 'POSS,3PL',
#'тәре' => 'POSS,3PL',
#'ҙары' => 'POSS,3PL',
#'ҙәре' => 'POSS,3PL',
#'дары' => 'POSS,3PL',
#'дәре' => 'POSS,3PL',
);

%imp_possessive = (			# неличная принадлежность.
'дыҡы' => 'IPOSS',
'деке' => 'IPOSS',
'ҙыҡы' => 'IPOSS',
'ҙеке' => 'IPOSS',
'ныҡы' => 'IPOSS',
'неке' => 'IPOSS',
'тыҡы' => 'IPOSS',
'теке' => 'IPOSS',
'дөкө' => 'IPOSS',
'ҙөкө' => 'IPOSS',
'доҡо' => 'IPOSS',
'ҙоҡо' => 'IPOSS',
'тоҡо' => 'IPOSS',
'төкө' => 'IPOSS',
'ноҡо' => 'IPOSS',
'нөкө' => 'IPOSS',
'дағы' => 'IPOSS',
'дәге' => 'IPOSS',
'ҙәге' => 'IPOSS',
'ҙағы' => 'IPOSS',
'лағы' => 'IPOSS',
'ләге' => 'IPOSS',
#'ғы' => 'IPOSS',
#'ге' => 'IPOSS', 
);

%casus = (				# падеж
'дың' => 'GEN', 
'дең' => 'GEN', 
'доң' => 'GEN', 
'дөң' => 'GEN', 
'тың' => 'GEN', 
'тең' => 'GEN', 
'тоң' => 'GEN', 
'төң' => 'GEN', 
'ҙың' => 'GEN', 
'ҙең' => 'GEN', 
'ҙоң' => 'GEN', 
'ҙөң' => 'GEN', 
'ның' => 'GEN', 
'нең' => 'GEN', 
'ноң' => 'GEN', 
'нөң' => 'GEN', 
'ға' => 'DAT', 
'гә' => 'DAT',
'кә' => 'DAT', 
'ҡа' => 'DAT', 
'а' => 'DAT',
'ә' => 'DAT',
'на' => 'DAT',
'нә' => 'DAT',
'ңә' => 'DAT',
'ды' => 'ACC', 
'де' => 'ACC', 
'до' => 'ACC', 
'дө' => 'ACC', 
'ты' => 'ACC', 
'те' => 'ACC', 
'то' => 'ACC', 
'тө' => 'ACC', 
'ҙы' => 'ACC', 
'ҙе' => 'ACC', 
'ҙо' => 'ACC', 
'ҙө' => 'ACC', 
'ны' => 'ACC', 
'не' => 'ACC', 
'но' => 'ACC', 
'нө' => 'ACC', 
'н' => 'ACC',
'дан' => 'ABL', 
'дән' => 'ABL', 
'тан' => 'ABL', 
'тән' => 'ABL', 
'ҙан' => 'ABL', 
'ҙән' => 'ABL', 
'нан' => 'ABL', 
'нән' => 'ABL', 
#'ан' => 'ABL', 
#'ән' => 'ABL', 
'да' => 'LOC', 
'дә' => 'LOC', 
'та' => 'LOC', 
'тә' => 'LOC', 
'ҙа' => 'LOC', 
'ҙә' => 'LOC', 
'ла' => 'LOC', 
'лә' => 'LOC', 
#'ндә' => 'LOC',
#'нда' => 'LOC',
'ендә' => 'LOC',
'ында' => 'LOC',
'өндә' => 'LOC',
'дағы' => 'LOC', 
'дәге' => 'LOC',
'һыҙ' => 'ABE',
'һеҙ' => 'ABE',
'һоҙ' => 'ABE',
'һөҙ' => 'ABE', 
);

%pluralis = (				# множественное число
'лар' => 'PL',
'ләр' => 'PL',
'тар' => 'PL',
'тәр' => 'PL',
'дар' => 'PL',
'дәр' => 'PL',
'ҙәр' => 'PL',
'ҙар' => 'PL',
'нар' => 'dial.PL',
'нәр' => 'dial.PL',
);

%subst_derivation = (			# продуктивный словообразовательный аффикс абстрактных существительных
'лыҡ' => 'DERIV.ABSTR',
'лек' => 'DERIV.ABSTR',
'лығ' => 'DERIV.ABSTR',
'лег' => 'DERIV.ABSTR',
'лоҡ' => 'DERIV.ABSTR',
'лөк' => 'DERIV.ABSTR',
'лоғ' => 'DERIV.ABSTR',
'лөг' => 'DERIV.ABSTR',
);

%subst_derivation_agens = (		# продуктивный словообразовательный аффикс деятеля
'сы' => 'DERIV.AGENS',
'се' => 'DERIV.AGENS',
'со' => 'DERIV.AGENS',
'сө' => 'DERIV.AGENS',
);

%assimilation = ( 			# аффикс уподобления. Омонимичен форме настоящего времени.
'дай' => 'ASSIM',
'дәй' => 'ASSIM',
'тай' => 'ASSIM',
'тәй' => 'ASSIM',
'ҙай' => 'ASSIM',
'ҙәй' => 'ASSIM',
'лай' => 'ASSIM',
'ләй' => 'ASSIM',
);

%distinctive = (			# выделительность у числительных
'өһө' => 'DIST',
'еһе' => 'DIST',
'ыһы' => 'DIST',
'һө' => 'DIST',
'һе' => 'DIST',
'һы' => 'DIST',
);


%ordinality = (				# порядковость у числительных
'нсы' => 'ORD',
'нсе' => 'ORD',
'енсе' => 'ORD',
'ынсы' => 'ORD',
'өнсө' => 'ORD',
);

%collective = (				# собирательность числительных
'әү' => 'COL',
'ау' => 'COL',
);

%approx = (				# приблизительность числительных
'лап' => 'APRX',
'ләп' => 'APRX',
'лаған' => 'APRX',
'ләгән' => 'APRX',
);

%divis = (				# разделительность числительных
'ар' => 'DIVIS',
'әр' => 'DIVIS',
'шар' => 'DIVIS',
'шәр' => 'DIVIS',
'ышар' => 'DIVIS',
'ешәр' => 'DIVIS',
'өшәр' => 'DIVIS',
);

%compar = (				# сравнительная степень адъективов
'раҡ' => 'COMP',
'рәк' => 'COMP',
'ыраҡ' => 'COMP',
'ораҡ' => 'COMP',
'ерәк' => 'COMP',
'өрәк' => 'COMP',
);

%acyclic = (				# аффикс непериодического действия.
'ҡыла' => 'ACYCL',
'келә' => 'ACYCL',
'ғыла' => 'ACYCL',
'гелә' => 'ACYCL',
'штыр' => 'ACYCL',
'штер' => 'ACYCL',
'ыштыр' => 'ACYCL',
'ештер' => 'ACYCL',
);

%gerund = (				# деепричастие
'п' => 'GER',
'ып' => 'GER',
'еп' => 'GER',
'оп' => 'GER',
'өп' => 'GER',
'ғас' => 'GER',
'гәс' => 'GER',
'ҡас' => 'GER',
'кәс' => 'GER',
'ғансы' => 'GER',
'гәнсе' => 'GER',
'ҡансы' => 'GER',
'кәнсе' => 'GER',
'ҡанса' => 'GER',
'кәнсә' => 'GER',
'ғанса' => 'GER',
'гәнсе' => 'GER',
'ынса' => 'GER',
'енсә' => 'GER',
'майынса' => 'GER',
'мәйенсә' => 'GER',
'майса' => 'GER',
'мәйсә' => 'GER',
'йынса' => 'GER',
'йенсә' => 'GER',
);

%genus = (				# залог
#'н' => 'REFL',
'ын' => 'REFL',
'ен' => 'REFL',
'л' => 'PASS',
'ыл' => 'PASS',
'ел' => 'PASS',
'ол' => 'PASS',
'өл' => 'PASS',
'н' => 'REFL/PASS',
'ын' => 'PASS',
'ен' => 'PASS',
'он' => 'PASS',
'өн' => 'PASS',
'ш' => 'RECP',
'ыш' => 'RECP',
'еш' => 'RECP',
'ош' => 'RECP',
'өш' => 'RECP',
'дыр' => 'CAUS',
'дер' => 'CAUS',
'тыр' => 'CAUS',
'тер' => 'CAUS',
'ҙыр' => 'CAUS',
'ҙер' => 'CAUS',
'т' => 'CAUS',
'ҡыр' => 'CAUS',
'кер' => 'CAUS',
'ғыр' => 'CAUS',
'гер' => 'CAUS',
);

%negation = (				# отрицание
'ма' => 'NEG',
'мә' => 'NEG',
'маҫ' => 'NEG.FUT.INDF',
'мәҫ' => 'NEG.FUT.INDF',
);

%person = (				# лицо
'м' => '1SG',
'ым' => '1SG',
'ем' => '1SG',
'мен' => '1SG',
'мын' => '1SG',
'һең' => '2SG',
'һың' => '2SG',
'һын' => '3SG',
'һен' => '3SG',
'һон' => '3SG',
'беҙ' => '1PL',
'быҙ' => '1PL',
'ҡ' => '1PL',
'к' => '1PL',
'һегеҙ' => '2PL',
'һығыҙ' => '2PL',
'ғыҙ' => '2PL',
'лар' => '3PL',
'ләр' => '3PL',
'ҙәр' => '3PL',
'ҙар' => '3PL',
); 

%tense_pres = (				# время
'а' => 'PRES',
'я' => 'PRES',
'ә' => 'PRES',
'й' => 'PRES',
'ды' => 'PST.DEF',
'де' => 'PST.DEF',
'до' => 'PST.DEF',
'дө' => 'PST.DEF',
'ҙы' => 'PST.DEF',
'ҙе' => 'PST.DEF',
'ҙо' => 'PST.DEF',
'ҙө' => 'PST.DEF',
'ты' => 'PST.DEF',
'те' => 'PST.DEF',
'то' => 'PST.DEF',
'тө' => 'PST.DEF',
'ны' => 'PST.DEF',
'не' => 'PST.DEF',
'но' => 'PST.DEF',
'нө' => 'PST.DEF',
);

%tense_pst_indf = (
'ған' => 'PST.INDF',
'гән' => 'PST.INDF',
'ҡан' => 'PST.INDF',
'кән' => 'PST.INDF',
);

%tense_fut_indf = (
'р' => 'FUT.INDF',
'ыр' => 'FUT.INDF',
'ер' => 'FUT.INDF',
'ор' => 'FUT.INDF',
'өр' => 'FUT.INDF',
#'ҫ' => 'FUT.INDF',
'маҫ' => 'NEG,FUT.INDF',
'мәҫ' => 'NEG,FUT.INDF',
);

%tense_fut_def = (
'асаҡ' => 'FUT.DEF',
'әсәк' => 'FUT.DEF',
'ясаҡ' => 'FUT.DEF',
'йәсәк' => 'FUT.DEF',
);

%mood = (				# наклонение
'маҡсы' => 'DESI',
'мәксе' => 'DESI',
'маҡ' => 'DESI',
'мәк' => 'DESI',
'һа' => 'COND',
'һә' => 'COND',
'ғы' => 'OPT',
'ге' => 'OPT',
'ҡы' => 'OPT',
'ке' => 'OPT',
'һы' => 'OPT',
'һе' => 'OPT',
'һо' => 'OPT',
'һө' => 'OPT',
);

%infinitive = (				# инфинитив
'рға' => 'INF',
'ргә' => 'INF',
'ырға' => 'INF',
'ергә' => 'INF',
'орға' => 'INF',
'өргә' => 'INF',
);

%supin = (				# имя действия
'у' => 'SUP',
'ү' => 'SUP',
'ыу' => 'SUP',
'еү' => 'SUP',
'оу' => 'SUP',
'өү' => 'SUP',
);
