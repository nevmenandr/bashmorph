
dbmopen (%subs_bash_nat, "dict/subs_bash_nat", 0666);	# подгружаются словари по частям речи
dbmopen (%subs_rus_adop, "dict/subs_rus_adop", 0666);
dbmopen (%verb, "dict/verb", 0666);
dbmopen (%adj, "dict/adj", 0666);
dbmopen (%num, "dict/num", 0666);
dbmopen (%spro, "dict/spro", 0666);
dbmopen (%part, "dict/part", 0666);
dbmopen (%intj, "dict/intj", 0666);
dbmopen (%post, "dict/post", 0666);
dbmopen (%conj, "dict/conj", 0666);

%fault = ();
%susp = ();

$digit_name = 1;

chdir "/home/boris/parser/new-lex/"; 

$filetrue = 0;

while ($filetrue == 0) {

$tetxtname = "dict-err-".$digit_name.".txt";

if (-e $tetxtname) {
	$filetrue = 0;
} else {
	$filetrue = 1;
	open (FAULSE, ">$tetxtname");
}

$digit_name++;

}

$digit_name = $digit_name-1;

$tetxtname = "dict-susp-".$digit_name.".txt";
open (SUSPICIOUS, ">$tetxtname");


chdir "/home/boris/parser/corpus"; 
 @list = <*>;
 foreach (@list) {
 $textname = $_;
 #$textname =~ s/\.\w\w\w//;
 open ($textname, "$_");	
 print "$textname \n"; 
 
 $textname1 = "$textname.tagged";
 
  open ($textname1, ">/home/boris/parser/corpus-tagged/$textname1") || die;

while (<$textname>)	{				# построчное считывание данных
 
 utf8::decode($_);					# установка флага utf-8
 
 chomp;								# вырезание перевода строки
 @tokens = split(/\s+/, $_);			# разбиение на словоформы
 foreach (@tokens) {					# обработка строки, пока не кончатся словоформы
 
 $lex_dic = "";
 
  $word_in_text = $_;							# переменная с формой для анализа
  
  print $textname1 "$word_in_text";

$word_in_text =~ s/\.|,|!|\?|:|;|\(|\)|\*|—|<.+?>|&.+?;|"|«|»| - |#|…|№|€|•|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'//g;
$word_in_text =~ s/&|<|>|\d//g;

if ($word_in_text =~ /[a-zA-Z]/) {print $textname1 " "; next;}

  $wordlength = length($word_in_text);			# определение длины слова в символах
  if ($wordlength == 1) {print OUTPUTF " "; next;};	# переход к следующей итерации, если длина слова в одну букву

if ($word_in_text =~ /-/) {
	@hyphen = split(/-/, $word_in_text);
	
	foreach $part_of_hyphen (@hyphen) {
		
  $wordlength = length($part_of_hyphen);			# определение длины слова в символах
  if ($wordlength == 1) {print OUTPUTF " "; next;};	# переход к следующей итерации, если длина слова в одну букву
  
		@analysis_results_formed = kernel_morph($part_of_hyphen);
		
#### <вывод с "-">
	
print $textname1 "{";	
$lex_dic = "$word_in_text\{";

$i = 0;
foreach (@analysis_results_formed) {
if ($i > 0) {print $textname1 "|";
$lex_dic = "$lex_dic\|";

}
	print $textname1 "$_";
	$lex_dic = "$lex_dic$_";
	$i++;
}
print OUTPUTF "} ";
$lex_dic = "$lex_dic}";

#### </вывод с "-">
		
	}
	
	}

else {
@analysis_results_formed = kernel_morph($word_in_text);

#### <вывод>
	
print $textname1 "{";	
$lex_dic = "$word_in_text\{";

$i = 0;
foreach (@analysis_results_formed) {
if ($i > 0) {print $textname1 "|";
$lex_dic = "$lex_dic|";}
	print $textname1 "$_";
	$lex_dic = "$lex_dic$_";
	$i++;
}
print $textname1 "} ";
$lex_dic = "$lex_dic\}";

#### </вывод>

}


if ($lex_dic =~ /\?\?/) {$fault{$lex_dic}++;}
else {if ($lex_dic =~ /\?/) {$susp{$lex_dic}++;}}
 
 }												# скобка, закрывающая цикл обработки токенов
 
 print $textname1 "\n";							# отбивка строки
 
}

close ($textname);
close ($textname1);

}	

for (sort { $fault{$b} <=> $fault{$a} } keys %fault) {
	$form = $_;
	$file = $fault{$form};
	print FAULSE "$form ($file)\n";
}

for (sort { $susp{$b} <=> $susp{$a} } keys %susp) {
	$form = $_;
	$file = $susp{$form};
	print SUSPICIOUS "$form ($file)\n";
}		
