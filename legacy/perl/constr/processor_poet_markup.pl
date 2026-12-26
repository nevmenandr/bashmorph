
dbmopen (%subs_bash_nat, "dict/subs_bash_nat", 0666);	
dbmopen (%subs_rus_adop, "dict/subs_rus_adop", 0666);
dbmopen (%verb, "dict/verb", 0666);
dbmopen (%adj, "dict/adj", 0666);
dbmopen (%num, "dict/num", 0666);
dbmopen (%spro, "dict/spro", 0666);
dbmopen (%part, "dict/part", 0666);
dbmopen (%intj, "dict/intj", 0666);
dbmopen (%post, "dict/post", 0666);
dbmopen (%conj, "dict/conj", 0666);


%err = ();
%err_count = ();
%err_files = ();

open (ERR_F, ">/home/boris/parser/new-lex/poem_problem.txt");

$number_of_words_in_corpus = 0;
$number_of_lines_in_corpus = 0;

$date_limit_1 = 1900;
$date_limit_2 = 2010;

 chdir "/home/boris/parser/poettexts"; 
 #chdir "/home/boris/parser/poet-mark"; 
 
 @list = <*.txt>; 
 
 $file_name_tmpl = "id-poem-";
 
 $i_poem = 0;
 $flag = 0; 
 $date = "";
 $words_in_poem = 0;
 
 $i = 1;
 @poem_array = ();
   
 foreach (@list) {
 $textname = $_;
 $textname =~ s/\.\w\w\w//;
 open ($textname, "$_");
 
 while (<$textname>) {
	 utf8::decode($_);
 chomp;
 $_ =~ s/\t/ /g;

if ($_ =~ /<nd>/) {$_ =~ s/<nd>/<n>/}

if ($_ =~ /<a>/) {if ($i_poem > 0) {&poemformer;} $author = $_;
 # $author = s/^\xEF\xBB\xBF//; 
 $author =~ s/<a>\s+//; $author =~ s/<a>//;  print "$author\n"; 
  #utf8::encode($author); 
 next;}	
 
if ($_ =~ /<n>/) {if ($i_poem > 0) {&poemformer; $poemname = $_; $poemname =~ s/<n>//; $flag = 1; next;} else {$poemname = $_; $poemname =~ s/<n>//; $flag = 1; $i_poem = 1; next;}}

if ($_ =~ /<&>/) {if ($i_poem > 0) {if ($flag == 0) {&poemformer; $poemname = $_; $poemname =~ s/<&>//;} $flag = 0; $_ =~ s/<&>//;} else {$poemname = $_; $poemname =~ s/<&>//; $flag = 0; $_ =~ s/<&>//; $i_poem = 1;}}
 
if ($_ =~ /<#>/) {$date_raw = $_; 

$count_date = 0;
while ($date_raw =~ /\d/gi) {$count_date++;}

if ($count_date == 4) {
	$date_raw =~ /(\d{4})/; 
	$date = $1;
	$date2 = "";
	}

if ($count_date == 8) {
	$date_raw =~ /(\d{4}).+?(\d{4})/; 
	$date = $1;
	$date2 = $2;
	}

 next;} 

next if ($_ =~ /<nn>/);
next if ($_ eq "<**>");
next if ($_ eq "</**>");

$status = "verse";
if ($_ =~ /<pr>/) {$status = "prose"; $_ =~ s/<pr>//g; $_ =~ s/<\/pr>//g;};
if ($_ =~ /<rm>/) {$status = "prose"; $_ =~ s/<rm>//g; $_ =~ s/<\/rm>//g;};
if ($_ eq "<*>") {$status = "space"};
 
 $origin_string = $_;
 $origin_string =~ s/\s+/ /g;
 $origin_string =~ s/ !/!/g;
 $origin_string =~ s/« /«/g;
 $origin_string =~ s/ »/»/g;
 $origin_string =~ s/ \?/?/g;
 $origin_string =~ s/ \././g;
 $origin_string =~ s/ ,/,/g;
 $origin_string =~ s/\( /(/g;
 $origin_string =~ s/ \)/)/g;
 $origin_string =~ s/ :/:/g;
 $origin_string =~ s/ ;/;/g;
 $origin_string =~ s/ …/…/g;
 
 $origin_string =~ s/ - /— /g;
 $origin_string =~ s/ — /— /g;


 
 if ($status eq "prose") {$quant_syll = 0;}
 else {
	 if ($status eq "space") {$quant_syll = 0;}
	 else {	 
 $quant_syll = &count_syllab($origin_string); 
 $status = "verse";
 }
}
 
 $pref = "id_string='$i'";
 
@words_in_string = split(/ /,$origin_string);

$current_words = 0;

foreach $current_word (@words_in_string) {
	
	next if ($current_word eq "-");
	next if ($current_word eq "—");

	$current_words++;
	}
	
if ($i == 1) { 
 if ($status ne "prose") {
	 if ($quant_syll == 0) {next;}
	 }
}

$words_in_poem = $words_in_poem+$current_words;

$new_string = "$pref line='$origin_string' metr='$quant_syll' status='$status' wordcount='$current_words'";
push (@poem_array,$new_string);


 
 $i++;
 
}

 close ($textname);
 
 }
 
 &poemformer;

sub poemformer {
	
	$poemname =~ s/^\s//;
	
		$fhandle = $file_name_tmpl.$i_poem;
		$fname = $fhandle.".prs";
		
		open ($fhandle, ">:encoding(UTF-8)", "/home/boris/parser/armenian/engine/bashcorpus/languages/bashkir/parsed_data/$fname");
		#print $fhandle chr(0xFEFF);

$first_line_raw = $poem_array[0];
$first_line_raw =~ /line='(.+?)'/;
$first_line = $1;

if (defined($date)) {if ($date > 0) {} else {$date = $date_limit_1; $date2  = $date_limit_2;}} else {$date = $date_limit_1; $date2  = $date_limit_2;}


if ($first_line eq "' metr=") {$first_line = $poemname}
if ($first_line eq $poemname) {} else {$poemname = "$poemname ($first_line)"}


$space_f = 0;
$num_last = $i;

while ($space_f == 0) {
	$index_last = $num_last - 1;
	$last_string = $poem_array[$index_last];
	if ($last_string =~ /[а-я]/) {$lines_in_poem = $num_last; $space_f = 1;}
	else {$num_last--; $space_f = 0;}
	if ($num_last == 0) {$space_f = 1;}
	}

if ($num_last == 0) {goto TAB2}



#utf8::encode($poemname);

$poemname =~ s/\t/ /g;

print $fhandle "#sentno	#wordno	#lang	#graph	#word	#indexword	#nvars	#nlems	#nvar	#lem	#trans	#trans_ru	#lex	#gram	#flex	#punctl	#punctr	#sent_pos
#meta.docid\t$i_poem
#meta.author\t$author
#meta.title\t$poemname
#meta.date1\t$date
#meta.date2\t";
if (defined($date2)) {if ($date2 > 0) {
	if ($date2 == $date_limit_2) {
		if ($date == $date_limit_1) {
			print $fhandle "$date2";
			}
		}
		else {
	print $fhandle "$date2";
	}
	} else {print $fhandle $date}} else {print $fhandle $date}
#if (defined($date2)) {if ($date2 > 0) {print $fhandle $date2} else {print $fhandle "$date_limit_2"}} else {print $fhandle "$date_limit_2"}


print $fhandle "\n#meta.genre\tverse
#meta.words\t$words_in_poem
#meta.sentences\t$lines_in_poem
#meta.date_displayed\t";
if (defined($date2)) {if ($date2 > 0) {
	if ($date2 == $date_limit_2) {
		if ($date == $date_limit_1) {
			print $fhandle "——";
			}
		}
		else {
	print $fhandle "$date—$date2";
	}
	} else {print $fhandle $date}} else {print $fhandle $date}

print $fhandle "\n";
		
$number_of_lines_in_corpus = $number_of_lines_in_corpus + $lines_in_poem;	
$number_of_words_in_corpus = $number_of_words_in_corpus + $words_in_poem;
		
	foreach $full_string (@poem_array) {

		
		$full_string =~ /id_string='(.+?)' line='(.+?)' metr='(.+?)' status='(.+?)' wordcount='(.+?)'/;
		$string_num = $1;
		$line = $2;
		$metr = $3;
		$stat = $4;
		$current_words = $5;
		
	
			
			 if ($stat eq "space") {
				 print $fhandle "$string_num\t1\t\t\t \t\t\t\t\t\t\t\t\t\t\t\t\\n\t\n";
				 }
			 else {
			
		@words_in_str = split(/ /, $line);
	
		$ii = 1;
		
		  foreach $word_in_text (@words_in_str) {

				next if ($word_in_text eq "-");
				next if ($word_in_text eq "—");
				
				$position_in_string = "";
					  
			  if ($word_in_text =~ /\.|,|!|\?|:|;|\(|\)|\*|—|"|«|»|-|#|…|№|€|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'/) {
				  if ($word_in_text =~ /^\.|,|!|\?|:|;|\(|\)|\*|—|"|«|»|-|#|…|№|€|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'/) {
						$word_in_text =~ /^(\.|,|!|\?|:|;|\(|\)|\*|—|"|«|»|-|#|…|№|€|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|')/;
						$prev_punkt = $1;					  
					  }
					  
					  else {$prev_punkt = "";}

				  if ($word_in_text =~ /\.|,|!|\?|:|;|\(|\)|\*|—|"|«|»|-|#|…|№|€|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'$/) {
						$word_in_text =~ /(\.|,|!|\?|:|;|\(|\)|\*|—|"|«|»|-|#|…|№|€|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|')$/;
						$next_punkt = $1;					  
					  }
					  
					  else {$next_punkt = "";}
				  } else {$prev_punkt = ""; $next_punkt = "";}
			  
		if ($ii == 1) {$position_in_string = "bos";}
		if ($ii == $current_words) {$position_in_string = "eos"; $next_punkt = "$next_punkt\\n"}
			  
			  $word_in_text =~ s/\.|,|!|\?|:|;|\(|\)|\*|—|"|«|»|-|#|…|№|€|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'//g;
			  
			  
			  @array_letters = split(//, $word_in_text);
			  $first_letter = $array_letters[0];
			  if ($first_letter =~ /[А-ЯҒҠҺҘҪҢӨҮӘ]/) {$caps = "cap";
			    if ($word_in_text =~ /[а-яғҡһҙҫңөүә]/) {}
			      else {$caps = "caps";}
			  }
			  else {$caps = "";}
			  

			  
			  if ($word_in_text =~ /<rus>/) {
				  
				  $word_in_text =~ s/<rus>//;
				  $word_in_text =~ s/<\/rus>//;
				  
				  $syll_f_mark = "syll$metr";
				  
				  if(utf8::is_utf8($syll_f_mark)) {}
				  else {$syll_f_mark = ""} 
				  if(utf8::valid($syll_f_mark)) {}
				  else {$syll_f_mark = ""}
				  
				  if(utf8::is_utf8($prev_punkt)) {}
				  else {$prev_punkt = ""} 
				  if(utf8::valid($prev_punkt)) {}
				  else {$prev_punkt = ""}
				  
				  if(utf8::is_utf8($next_punkt)) {}
				  else {$next_punkt = ""} 
				  if(utf8::valid($next_punkt)) {}
				  else {$next_punkt = ""}
				  
				  if(utf8::is_utf8($word_in_text)){if(utf8::valid($word_in_text)){
					  print $fhandle "$string_num\t$ii\trus\t$caps\t$word_in_text\t\t1\t1\t1\t$word_in_text\t$word_in_text\t\t\t$syll_f_mark\t\t$prev_punkt\t$next_punkt\t$position_in_string\n";
					  }}
				  
				  }
			  else {
			  
			  @analysis_results_formed = kernel_morph($word_in_text);
			  
			  $anal_count = @analysis_results_formed;
			  
			  %lemms = ();
			  
			  $word_err_fl = 0;
			  
			  foreach $ited_an (@analysis_results_formed) {
				  
				  $ited_an =~ s/clit\.//;
				  $ited_an =~ s/3SG\/PL/3SG_PL/;
				  $ited_an =~ s/REFL\/PASS/REFL_PASS/;
				  
				  if ($ited_an =~ /\?/) {
					$word_err_fl = 1;
				  }
				  
				  if ($ited_an =~ /=/) {
				  
				  $ited_an =~ /^(.+?)=/;
				  $lemm_an = $1;
				  $lemm_an =~ s/^(.+?)\+.+/$1/;
					}
					else {$lemm_an = $ited_an}
				  
				  $lemms {$lemm_an} = 1;
				  
				  
				  }
				  
			  $nlems = keys( %lemms );
			  
			  $iii = 1;

			if ($word_err_fl == 1) {
				$word_in_text_for_hash = $word_in_text;
				$word_in_text_for_hash =~ tr/ЙЦУКЕЁёНГЩЗЪФЫВАПРОЛДЖЭЧМИЬБЮҒҠҺҘҪҢӨƟҮӘЯСТШХ/йцукееенгщзъфывапролджэчмиьбюғҡһҙҫңөөүәястшх/;	
				
				$err_count{$word_in_text_for_hash}++;
				if (defined ($err_files{$word_in_text_for_hash})) {
					$tmp_files = $err_files{$word_in_text_for_hash};
					$tmp_files = "$tmp_files, $textname";
					$err_files{$word_in_text_for_hash} = $tmp_files;
					}
				else {$err_files{$word_in_text_for_hash} = $textname}
	
				}



#utf8::encode($word_in_text);

			  
			  foreach $ited_an (@analysis_results_formed) {
			  
			  if ($ited_an =~ /=/) {
				  $ited_an =~ /^(.+?)=/;
				  $lemm_an_raw = $1;
			  }
			  else {$lemm_an_raw = $ited_an}
			  
			  if ($lemm_an_raw =~ /\+/) {
				  $lemm_an_raw =~ /^(.+?)\+(.+?)$/;
				  
				  $lemm_an = $1;
				  $affix_chain = $2;
				  
				 
			  }
			  
			  else {$affix_chain = ""; $lemm_an = $lemm_an_raw;}
				  
				  $lemm_an =~ s/\?//g;	
				  $affix_chain =~ s/\+/ /g;	  

				  if ($ited_an =~ /=".+?"=/) {$ited_an =~ /="(.+?)"=(.+?)=(.+)/; $trans_an = $1; $part_of_speech = $2; $anal_raw = $3;} else {$trans_an = ""; $ited_an =~ /=(.+?)$/; $part_of_speech = $1; $anal_raw = "";};
				  
				  $trans_an =~ s/║/, /g;
				  $anal_raw =~ s/,/ /g;
				  $anal_raw =~ s/\./_/g;
				  
				  $syll_f_mark = "syll$metr";
				  
				  if ($anal_raw eq "") {$anal_mark = $syll_f_mark; $err_anal_f = "";} else {
					  $anal_mark = "$anal_raw $affix_chain $syll_f_mark"; 
					  if ($word_err_fl == 1) {$err_anal_f = "$anal_raw"; $err{$word_in_text_for_hash} = $err_anal_f;}
					  
					  }


#utf8::encode($lemm_an);
#utf8::encode($trans_an);
#utf8::encode($anal_mark);				  
			  
			  	if(utf8::is_utf8($syll_f_mark)) {}
				  else {$syll_f_mark = ""} 
				  if(utf8::valid($syll_f_mark)) {}
				  else {$syll_f_mark = ""}
				  
				  if(utf8::is_utf8($prev_punkt)) {}
				  else {$prev_punkt = ""} 
				  if(utf8::valid($prev_punkt)) {}
				  else {$prev_punkt = ""}
				  
				  if(utf8::is_utf8($next_punkt)) {}
				  else {$next_punkt = ""} 
				  if(utf8::valid($next_punkt)) {}
				  else {$next_punkt = ""}
			  
			  if(utf8::is_utf8($word_in_text)){if(utf8::valid($word_in_text)){
			  print $fhandle "$string_num\t$ii\t\t$caps\t$word_in_text\t\t$anal_count\t$nlems\t$iii\t$lemm_an\t$trans_an\t\t$part_of_speech\t$anal_mark\t\t$prev_punkt\t$next_punkt\t$position_in_string\n";
			  }}
			  
			  $iii++;
			  
				}
			}
			  
			  if ($ii == $current_words) {goto TAB}
			  
			  
			  $ii++;
			  }
			}
		
		TAB:
		
		}
	close ($fhandle);	
	$i_poem++;
	
	TAB2:
	
	@poem_array = ();
	$flag = 0;
	$date = "";
	$date2 = "";
	$i = 1;
	$words_in_poem = 0;

	}

print "lines in corpus: $number_of_lines_in_corpus\nwords in corpus: $number_of_words_in_corpus\n";

print ERR_F "lines in corpus: $number_of_lines_in_corpus\nwords in corpus: $number_of_words_in_corpus\n\n";

for (sort { $err_count{$b} <=> $err_count{$a} } keys %err_count) {
	$form = $_;
	$count_err_d = $err_count{$form};
	$err_anal_str = $err{$form};
	$err_f = $err_files{$form};
	
	print ERR_F "$form ($err_anal_str) $count_err_d \t\t$err_f\n";
}

sub count_syllab {
my($string) = @_;
$countsyll = 0;
$count_u = 0;
$count_u_t = 0;
$count_yu = 0;
$count_yu_t = 0;

 while ($string =~ /а|е|ё|и|о|у|ы|э|ю|я|ө|ә|ү|А|Е|Ё|И|О|У|Ы|Э|Ю|Я|Ө|Ә|Ү/gi) {
 ++$countsyll; }	
 
 # |А|Е|Ё|И|О|У|Ы|Э|Ю|Я|Ө|Ә|Ү
 
 if ($string =~ /у/i) {
   while ($string =~ /(а|о|ы|я|А|О|Ы|Я)у/gi) {
   ++$count_u; }
   
   $countsyll = $countsyll - $count_u;
   
   if ($string =~ /(ру|ну)/i) {
     while ($string =~ /(ру(а|о|ы|я|А|О|Ы|Я)|ну(а|о|ы|я|А|О|Ы|Я))/gi) {$count_u_t++;}
	 $countsyll = $countsyll - $count_u_t;
	 }

 
 }
 
 if ($string =~ /ү/i) {while ($string =~ /(ә|е|ө|э|Ә|Е|Ө|Э)ү/gi) {++$count_yu;} 
 $countsyll = $countsyll - $count_yu;
   if ($string =~ /(ғү)/i) {
     while ($string =~ /ғү(ә|е|ө)/gi) {$count_yu_t++;}
	 $countsyll = $countsyll - $count_yu_t;}
	 
 
 
 }
 
 return ($countsyll);
 
 }
