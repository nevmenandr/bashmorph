
open (INPUTF, "input.txt") || die;	# открывается файл с входными данными
open (OUTPUTF, ">output.txt");		# открывается файл для вывода результата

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


while (<INPUTF>)	{				# построчное считывание данных
 
 utf8::decode($_);					# установка флага utf-8
 
 chomp;								# вырезание перевода строки
 @tokens = split(/\s+/, $_);			# разбиение на словоформы
 foreach (@tokens) {					# обработка строки, пока не кончатся словоформы
  $word_in_text = $_;							# переменная с формой для анализа
  
  print OUTPUTF "$word_in_text";

$word_in_text =~ s/\.|,|!|\?|:|;|\(|\)|\*|—|<.+?>|&.+?;|"|«|»| - |#|…|№|€|•|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'//g;
$word_in_text =~ s/&|<|>|\d//g;

if ($word_in_text =~ /[a-zA-Z]/) {print OUTPUTF " "; next;}

  $wordlength = length($word_in_text);			# определение длины слова в символах
  if ($wordlength == 1) {print OUTPUTF " "; next;};	# переход к следующей итерации, если длина слова в одну букву

if ($word_in_text =~ /-/) {
	@hyphen = split(/-/, $word_in_text);
	
	foreach $part_of_hyphen (@hyphen) {
	
  $wordlength = length($part_of_hyphen);			# определение длины слова в символах
  if ($wordlength == 1) {print OUTPUTF " "; next;};	# переход к следующей итерации, если длина слова в одну букву
	
		@analysis_results_formed = kernel_morph($part_of_hyphen);
		
#### <вывод>
	
print OUTPUTF "\{";	
$i = 0;
foreach (@analysis_results_formed) {
if ($i > 0) {print OUTPUTF "|";}
	print OUTPUTF "$_";
	$i++;
}
print OUTPUTF "} ";

#### </вывод>
		
	}
	
	}

else {
@analysis_results_formed = kernel_morph($word_in_text);

#### <вывод>
	
print OUTPUTF "\{";	
$i = 0;
foreach (@analysis_results_formed) {
if ($i > 0) {print OUTPUTF "|";}
	print OUTPUTF "$_";
	$i++;
}
print OUTPUTF "} ";

#### </вывод>

}



 
 }												# скобка, закрывающая цикл обработки токенов
 
 print OUTPUTF "\n";							# отбивка строки
 
}												# скобка, закрвающая считывание строк из файла
