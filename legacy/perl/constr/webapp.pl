
dbmopen (%subs_bash_nat, "/home/bashfak/dict/subs_bash_nat", 0666);	# подгружаются словари по частям речи
dbmopen (%subs_rus_adop, "/home/bashfak/dict/subs_rus_adop", 0666);
dbmopen (%verb, "/home/bashfak/dict/verb", 0666);
dbmopen (%adj, "/home/bashfak/dict/adj", 0666);
dbmopen (%num, "/home/bashfak/dict/num", 0666);
dbmopen (%spro, "/home/bashfak/dict/spro", 0666);
dbmopen (%part, "/home/bashfak/dict/part", 0666);
dbmopen (%intj, "/home/bashfak/dict/intj", 0666);
dbmopen (%post, "/home/bashfak/dict/post", 0666);
dbmopen (%conj, "/home/bashfak/dict/conj", 0666);




@analysis_results_formed = kernel_morph($string);

$stdout = "$string {";

foreach (@analysis_results_formed) {
if ($i > 0) {$stdout = $stdout."|";}
	$stdout = $stdout.$_;
	$i++;
}
$stdout = $stdout."} ";

$printout1 = "";

@items_1 = split(/{/, $stdout);

$text_form = $items_1[0];
$for_split = $items_1[1];
$for_split =~ s/}//;

@items_0 = split(/\|/, $for_split);
foreach $printout0 (@items_0) {

if ($printout0 =~ /=/) {
@items_2 = split(/=/, $printout0);

$divided_form = $items_2[0];
$translation = $items_2[1];
$part_of_speech = $items_2[2];
$razbor = $items_2[3];

if($translation =~ /POST|INTJ|PART|CONJ/) {$part_of_speech = $translation; $razbor = ""; $translation = "...";}

if ($part_of_speech =~ /S/) {$rusout = "существительное"; $bashout = "исем"; $typeout = "substantive";}
if ($part_of_speech =~ /V/) {$rusout = "глагол"; $bashout = "ҡылым"; $typeout = "verb";}
if ($part_of_speech =~ /ADJ/) {$rusout = "адъектив"; $bashout = "сифат"; $typeout = "adjective";}
if ($part_of_speech =~ /NUM/) {$rusout = "числительное"; $bashout = "һан"; $typeout = "numeral";}
if ($part_of_speech =~ /SPRO/) {$rusout = "местоимение"; $bashout = "алмаш"; $typeout = "pronoun";}
if ($part_of_speech =~ /PART/) {$rusout = "частица"; $bashout = "киҫәксә"; $typeout = "particle";}
if ($part_of_speech =~ /INTJ/) {$rusout = "междометие"; $bashout = "ымлыҡ"; $typeout = "interjunction";}
if ($part_of_speech =~ /POST/) {$rusout = "послелог"; $bashout = "бәйләүес"; $typeout = "postposition";}
if ($part_of_speech =~ /CONJ/) {$rusout = "союз"; $bashout = "теркәүес"; $typeout = "conjunction";}

if ($divided_form =~ /\+/) {
@items_4 = split(/\+/, $divided_form);
$first_form = $items_4[0];
}
else {$first_form = $divided_form}

if ($razbor ne "") {
@items_3 = split(/,/, $razbor);
foreach (@items_3){
	
	
if ($_ =~ /PL/) {$rusout_t = "во множественном числе"; $bashout_t = "күплек"; $typeout_t = "plural";}
if ($_ =~ /SG/) {$rusout_t = "в единственном числе"; $bashout_t = "берлек"; $typeout_t = "singular";}
if ($_ =~ /1SG/) {$rusout_t = "первое лицо единственного числа"; $bashout_t = "беренсе зат, берлек"; $typeout_t = "first person, singular";}
if ($_ =~ /2SG/) {$rusout_t = "второе лицо единственного числа"; $bashout_t = "икенсе зат, берлек"; $typeout_t = "second person, singular";}
if ($_ =~ /1PL/) {$rusout_t = "первое лицо множественного числа"; $bashout_t = "беренсе зат, күплек"; $typeout_t = "first person, plural";}
if ($_ =~ /2PL/) {$rusout_t = "второе лицо множественного числа"; $bashout_t = "икенсе зат, күплек"; $typeout_t = "second person, plural";}
if ($_ =~ /3PL/) {$rusout_t = "третье лицо множественного числа"; $bashout_t = "өсөнсө зат, күплек"; $typeout_t = "third person, plural";}
if ($_ =~ /clit.UNCERT/) {$rusout_t = "клитика со значением неуверенности"; $bashout_t = "килешһеҙлек"; $typeout_t = "uncertainty";}
if ($_ =~ /clit.UNDEF/) {$rusout_t = "клитика со значением предположительности"; $bashout_t = "икеләнеү"; $typeout_t = "undefiniteness";}
if ($_ =~ /clit.INTERROG/) {$rusout_t = "клитика со значением вопросительности"; $bashout_t = "һорау"; $typeout_t = "interrogative";}
if ($_ =~ /clit.REQUEST/) {$rusout_t = "клитика со значением просьбы"; $bashout_t = "үтенес"; $typeout_t = "request";}
if ($_ =~ /PRED.1SG/) {$rusout_t = "сказуемость, первое лицо единственного числа"; $bashout_t = "хәбәрлек, беренсе зат, берлек"; $typeout_t = "predicative, first person, singular";}
if ($_ =~ /PRED.2SG/) {$rusout_t = "сказуемость, второе лицо единственного числа"; $bashout_t = "хәбәрлек, икенсе зат, берлек"; $typeout_t = "predicative, second person, singular";}
if ($_ =~ /PRED.1PL/) {$rusout_t = "сказуемость, первое лицо множественного числа"; $bashout_t = "хәбәрлек, беренсе зат, күплек"; $typeout_t = "predicative, first person, plural";}
if ($_ =~ /PRED.2PL/) {$rusout_t = "сказуемость, второе лицо множественного числа"; $bashout_t = "хәбәрлек, икенсе зат, күплек"; $typeout_t = "predicative, second person, plural";}
if ($_ =~ /POSS.1SG/) {$rusout_t = "принадлежность, первое лицо единственного числа"; $bashout_t = "эйәлек, беренсе зат, берлек"; $typeout_t = "possessive, first person, singular";}
if ($_ =~ /POSS.2SG/) {$rusout_t = "принадлежность, второе лицо единственного числа"; $bashout_t = "эйәлек, икенсе зат, берлек"; $typeout_t = "possessive, second person, singular";}
if ($_ =~ /POSS.3SG\/PL/) {$rusout_t = "принадлежность, третье лицо единственного или множественного числа"; $bashout_t = "эйәлек, өсөнсө зат, берлек йәки күплек"; $typeout_t = "third person, singular or plural";}
if ($_ =~ /POSS.3SG/) {$rusout_t = "принадлежность, третье лицо единственного числа"; $bashout_t = "эйәлек, өсөнсө зат, берлек"; $typeout_t = "possessive, third person, singular";}
if ($_ =~ /POSS.1PL/) {$rusout_t = "принадлежность, первое лицо множественного числа"; $bashout_t = "эйәлек, беренсе зат, күплек"; $typeout_t = "possessive, first person, plural";}
if ($_ =~ /POSS.2PL/) {$rusout_t = "принадлежность, второе лицо множественного числа"; $bashout_t = "эйәлек, икенсе зат, күплек"; $typeout_t = "possessive, second person, plural";}
if ($_ =~ /IPOSS/) {$rusout_t = "неличная принадлежность"; $bashout_t = "эйәлек ялғауы"; $typeout_t = "impersonal possessive";}
if ($_ =~ /NOM/) {$rusout_t = "в основном падеже"; $bashout_t = "төп килеш"; $typeout_t = "nominative case";}
if ($_ =~ /GEN/) {$rusout_t = "в родительном падеже"; $bashout_t = "эйәлек килеш"; $typeout_t = "genitive case";}
if ($_ =~ /DAT/) {$rusout_t = "в дательном падеже"; $bashout_t = "төбәү килеш"; $typeout_t = "dative case";}
if ($_ =~ /ACC/) {$rusout_t = "в винительном падеже"; $bashout_t = "төшөм килеш"; $typeout_t = "accusative case";}
if ($_ =~ /ABL/) {$rusout_t = "в исходном падеже"; $bashout_t = "сығанаҡ килеш"; $typeout_t = "ablative case";}
if ($_ =~ /LOC/) {$rusout_t = "в местно-временном падеже"; $bashout_t = "урын-ваҡыт килеш"; $typeout_t = "locative case";}
if ($_ =~ /ABE/) {$rusout_t = "в абессиве"; $bashout_t = "юҡлыҡ килеш"; $typeout_t = "abessive case";}
if ($_ =~ /dial.PL/) {$rusout_t = "во множественном числе (диалектн.)"; $bashout_t = "күплек"; $typeout_t = "plural (dialect)";}
if ($_ =~ /DERIV.ABSTR/) {$rusout_t = "абстрактное"; $bashout_t = "абстракт"; $typeout_t = "abstract noun";}
if ($_ =~ /DERIV.AGENS/) {$rusout_t = "деятель"; $bashout_t = ""; $typeout_t = "agens noun";}
if ($_ =~ /ASSIM/) {$rusout_t = "со значением уподобления"; $bashout_t = "тәмҫил формаһы"; $typeout_t = "assimilation";}
if ($_ =~ /DIST/) {$rusout_t = "выделительное"; $bashout_t = "айырыу һаны"; $typeout_t = "distinctive";}
if ($_ =~ /COL/) {$rusout_t = "собирательное"; $bashout_t = "йыйыу һаны"; $typeout_t = "collective";}
if ($_ =~ /ORD/) {$rusout_t = "порядковое"; $bashout_t = "рәт һаны"; $typeout_t = "ordinary";}
if ($_ =~ /APRX/) {$rusout_t = "приблизительное"; $bashout_t = "сама һаны"; $typeout_t = "approximative";}
if ($_ =~ /DIVIS/) {$rusout_t = "разделительное"; $bashout_t = "бүлем һаны"; $typeout_t = "divisive";}
if ($_ =~ /COMP/) {$rusout_t = "сравнительная степень"; $bashout_t = "сағыштырыу дәрәжәһе"; $typeout_t = "comparative";}
if ($_ =~ /ACYCL/) {$rusout_t = "непериодическое действие"; $bashout_t = "шартлы күләм"; $typeout_t = "acyclic";}
if ($_ =~ /GER/) {$rusout_t = "деепричастие"; $bashout_t = "хәл ҡылым"; $typeout_t = "gerund";}
if ($_ =~ /IMP/) {$rusout_t = "повелительное наклонение, второе лицо, единственное число"; $bashout_t = "бойороҡ һөйкәлеше, икенсе зат, берлек"; $typeout_t = "imperative mood, second person, singular";}
if ($_ =~ /REFL/) {$rusout_t = "возвратный залог"; $bashout_t = "ҡайтым йүнәлеше"; $typeout_t = "reflexive genus";}
if ($_ =~ /PASS/) {$rusout_t = "страдательный залог"; $bashout_t = "төшөм йүнәлеше"; $typeout_t = "passive genus";}
if ($_ =~ /REFL\/PASS/) {$rusout_t = "возвратный или страдательный залог"; $bashout_t = "ҡайтым йәки төшөм йүнәлеше"; $typeout_t = "reflexive or passive genus";}
if ($_ =~ /RECP/) {$rusout_t = "взаимный залог"; $bashout_t = "уртаҡлыҡ йүнәлеше"; $typeout_t = "reciprocal genus";}
if ($_ =~ /CAUS/) {$rusout_t = "понудительный залог"; $bashout_t = "йөкмәтеү йүнәлеше"; $typeout_t = "causative genus";}
if ($_ =~ /NEG/) {$rusout_t = "отрицательная форма"; $bashout_t = "юҡлыҡ формаһы"; $typeout_t = "negation";}
if ($_ =~ /PRES/) {$rusout_t = "настоящее время"; $bashout_t = "хәҙерге заман"; $typeout_t = "present tense";}
if ($_ =~ /PST.DEF/) {$rusout_t = "прошедшее определённое время"; $bashout_t = "билдәле үткән заман"; $typeout_t = "past definite tense";}
if ($_ =~ /PST.INDF/) {$rusout_t = "прошедшее неопределённое время"; $bashout_t = "билдәһеҙ үткән заман"; $typeout_t = "past indefinite tense";}
if ($_ =~ /FUT.INDF/) {$rusout_t = "будущее неопределённое время"; $bashout_t = "билдәһеҙ киләсәк заман"; $typeout_t = "future indefinite tense";}
if ($_ =~ /FUT.DEF/) {$rusout_t = "будущее определённое время"; $bashout_t = "билдәле киләсәк заман"; $typeout_t = "future definite tense";}
if ($_ =~ /DESI/) {$rusout_t = "наклонение намерения"; $bashout_t = "теләк һөйкәлеше"; $typeout_t = "desiderative mood";}
if ($_ =~ /COND/) {$rusout_t = "условное наклонение"; $bashout_t = "шарт һөйкәлеше"; $typeout_t = "conditional mood";}
if ($_ =~ /OPT/) {$rusout_t = "желательное наклонение"; $bashout_t = "теләк һөйкәлеше"; $typeout_t = "optative mood";}
if ($_ =~ /INF/) {$rusout_t = "инфинитив"; $bashout_t = "уртаҡҡылым"; $typeout_t = "infinitive";}
if ($_ =~ /SUP/) {$rusout_t = "имя действия"; $bashout_t = "исем ҡылым"; $typeout_t = "supin";}



$rusout = "$rusout, $rusout_t";
$bashout = "$bashout, $bashout_t";
$typeout = "$typeout, $typeout_t";

$rusout_t = "";
$bashout_t = "";
$typeout_t = "";

  }
 }
}

else {$for_split =~ s/\?//g; $first_form = "$text_form: неизвестная форма"; $rusout = "бастард"; $typeout = "bastard"; $bashout = "билдәһеҙ форма"; $stdout = "$text_form {$text_form??}"; $translation = "неизвестно";}

$translation =~ s/"//g;

if ($translation == 1) {$translation = "значение в словарь пока не занесено"} #else {utf8::encode($translation); $translation = s/║/, /g;}

$printout1 = "$printout1
<h3>$first_form  ‘$translation’</h3> 
<p><i>$divided_form</i></p>
<p>русский: <font color=#000000>$rusout</font></p>
<p>башкирский: <font color=#000000>$bashout</font></p>
<p>английский: <font color=#000000>$typeout</font></p>
<p>стандартный вывод: <font color=#000000>$stdout</font></p>";

}
}

print "<h1>Программа автоматического анализа башкирской морфологии</h1>";
print "<h3> Версия: bashmorph-beta-0.5.3</h3>";
print "<p>&nbsp;</p><form method=\"post\" action=\"http://lcph.bashedu.ru/cgi-bin/parser.pl\">
<input  type=\"text\" name=\"word-to-parse\" value=\"$text_form\" onkeyup=\"getCaretPositions(this);\" onclick=\"getCaretPositions(this);\" id=\"textfield\" maxlength=\"20\" size=\"20\">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
<input type=\"submit\" name=\"submit\" value=\"Проанализировать\"></p>
</form>";

print "  <P><A href=\"javascript:keyb_change()\" onclick=\"javascript:blur()\" id=\"switch\" style=\"font-family:Tahoma;font-size:14px;text-decoration:none;border-bottom: 1px dashed #0000F0;color:#0000F0\">Экранная клавиатура</A></P>

  <DIV id=\"keyboard\"></DIV>

  <DIV id=\"k\"></DIV>";

print $printout1;

print "<p>&nbsp;</p><p>&nbsp;</p><p>&nbsp;<br>&nbsp;</p>
<a href='http://lcph.bashedu.ru/index.php?go=parserdoc'>Документация к парсеру</a>";


open (FOOTER, "/home/tim/www/lcph/footer.dat");
my @footer = <FOOTER>;
my $footer_var = join("", @footer);
print $footer_var;
