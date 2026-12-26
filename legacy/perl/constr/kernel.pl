
sub kernel_morph {
  
($word) = @_;
  
  %analysis_result = ();				# объявление хэша с результатами разборов
  %temporary_result = ();				# служебный хэш для сохранения промежуточных результатов
							# используется внутри разбора одной части речи и после обнуляется
									
  %analysis_array = ();					# дублирующий хэш словоформ для перебора анализов
  %temporary_array = ();				# дублирующий хэш для перебора словоформ при анализе
  
 #--------
 # понижение регистра, ё = е
 
 $word =~ tr/ЙЦУКЕЁёНГЩЗЪФЫВАПРОЛДЖЭЧМИЬБЮҒҠҺҘҪҢӨƟҮӘЯСТШХ/йцукееенгщзъфывапролджэчмиьбюғҡһҙҫңөөүәястшх/;
 
  
 
  $wordlength = length($word);			# определение длины слова в символах
  next if ($wordlength == 0);			# переход к следующей итерации, если длина слова нулевая


&global_patch;  
  
 						#====================================	
						# проверка по словарю служебных слов
  
  
 if (compar_dict_post($word)) {		# проверка по словарю послелогов
 ($analysis_result)->{$word} = ["", "POST", "", 3];		# добавление в хэш разборов
 $analysis_array{$word} = 1;
		}

 if (compar_dict_part($word)) {		# проверка по словарю частиц
  		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
  ($analysis_result)->{$chword} = ["", "PART", "", 3];	# добавление в хэш разборов
  $analysis_array{$chword} = 1;
		}

 if (compar_dict_intj($word)) {		# проверка по словарю междометий
  		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
 ($analysis_result)->{$chword} = ["", "INTJ", "", 3];		# добавление в хэш разборов
 $analysis_array{$chword} = 1;
		}

 if (compar_dict_conj($word)) {		# проверка по словарю союзов
  		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
  ($analysis_result)->{$chword} = ["", "CONJ", "", 3];	# добавление в хэш разборов
  $analysis_array{$chword} = 1;
		}	
		
		
						#------------------------------		
						# проверка, равна ли форма основе		

		
 if (compar_dict_subs_all($word)) {						# проверка по словарю существительных
 		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
  ($analysis_result)->{$chword} = ["", "S", "", 3];			# добавление в хэш разборов
  $analysis_array{$chword} = 1;
			}		

 if (compar_dict_spro($word)) {	 						# проверка по словарю местоимений
 		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
  ($analysis_result)->{$chword} = ["", "SPRO", "", 3];		# добавление в хэш разборов
  $analysis_array{$chword} = 1;
			}
			
 if (compar_dict_num($word)) {							# проверка по словарю числительных
  		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
 ($analysis_result)->{$chword} = ["", "NUM", "", 3];			# добавление в хэш разборов
 $analysis_array{$chword} = 1;
			}	
	
 if (compar_dict_adj($word)) {							# проверка по словарю признаковых слов
  		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
  ($analysis_result)->{$chword} = ["", "ADJ", "", 3];			# добавление в хэш разборов
  $analysis_array{$chword} = 1;
			}
		
 if (compar_dict_verb($word)) {							# проверка по словарю глагольных основ
  		if (defined $analysis_array{$word}) {
		$chword = $word;
		 while (defined $analysis_array{$chword}) {$chword = "`".$chword;}
		}
		else {$chword = $word;}
  ($analysis_result)->{$chword} = ["", "V", "", 3];			# добавление в хэш разборов
  $analysis_array{$chword} = 1;
			}			
			
						#------------------------------		
						# анализ аффиксальных форм частей речи
 
 
				#====================================
				# имя
				
		$part_of_speech_for_check = "S";							# переменная с идентификатором части речи
		($temporary_result)->{$word}=["",  "", $part_of_speech_for_check, 0];			# помещение исходной формы в служебный хэш
		$temporary_array{$word} = 1;
		
	

			#----------------
			# разбор аффиксов


		#-------------------
		# клитики (S) 

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }
		
		#-------------------
		# сказуемость (S)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "predicative", $part_of_speech_for_check);		# перебор служебного хэша с поиском сказуемости 
  }

		#-------------------
		# падеж (S)		

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);			# перебор служебного хэша с поиском падежа
  } 
 
		#-------------------
		# уподобление (S)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "assim", $part_of_speech_for_check);		# перебор служебного хэша с поиском уподобления 
  }  
  
		#-------------------
		# число (S)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }  
  
		#-------------------
		# неличная принадлежность (S)		

foreach $temp_form (keys %temporary_array) {
	$io_category = 0;
 	$io_category = affix_check($temp_form, "imp_possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
 	
 	if ($io_category > 0) {$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);}			# перебор служебного хэша с поиском падежа
 	
  }

		#-------------------
		# принадлежность (S)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }  

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive2", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности2 
  } 

		#-------------------
		# число (S)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }  

 		#-------------------
		# субстантивная деривация на -лыҡ/-лек (S)	 
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "subst_deriv", $part_of_speech_for_check);		# перебор хэша с поиском аффикса деривации 
  }  
  
  		#-------------------
		# субстантивная деривация на -сы/-се (S)
		
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "subst_deriv_agens", $part_of_speech_for_check);		# поиск аффикса деривации на -сы
  }  
  
&hash_result_adding;

		
				#======================================
				# местоимение

		$part_of_speech_for_check = "SPRO";							# переменная с идентификатором части речи
		($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];			# помещение исходной формы в служебный хэш
		$temporary_array{$word} = 1;
		
		#-------------------
		# клитики (SPRO)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    } 				

		#-------------------
		# уподобление (SPRO)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "assim", $part_of_speech_for_check);		# перебор служебного хэша с поиском уподобления 
  }

		#-------------------
		# неличная принадлежность (SPRO)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "imp_possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }

		#-------------------
		# падеж (SPRO)		
  
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);			# перебор служебного хэша с поиском падежа 
  }
  
 		#-------------------
		# принадлежность (SPRO)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }

 		#-------------------
		# число (SPRO)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }  


&clean_num_spro;
&patch_spro;
&hash_result_adding;
		
		
				#======================================
				# числительное
 
		$part_of_speech_for_check = "NUM";						# переменная с идентификатором части речи
		($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];		# помещение исходной формы в служебный хэш
		$temporary_array{$word} = 1;
		
		#-------------------
		# клитики (NUM)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }   	

		#-------------------
		# сказуемость (NUM)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "predicative", $part_of_speech_for_check);		# перебор служебного хэша с поиском сказуемости 
  }

		#-------------------
		# неличная принадлежность (NUM)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "imp_possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }
  
 		#-------------------
		# падеж (NUM)		
  
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);			# перебор служебного хэша с поиском падежа 
  }  
  
 		#-------------------
		# принадлежность (NUM)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }

		#-------------------
		# уподобление (NUM)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "assim", $part_of_speech_for_check);		# перебор служебного хэша с поиском уподобления 
  }

		#-------------------
		# число (NUM)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  } 

		#-------------------
		# выделительность (NUM)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "distinctive", $part_of_speech_for_check);			# перебор служебного хэша с поиском выделительности 
  } 

  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "distinctive2", $part_of_speech_for_check);			# перебор служебного хэша с поиском выделительности 
  }
 
 		#-------------------
		# приблизительность и порядковость vs. собирательность vs. разделительность (NUM)	
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "approx", $part_of_speech_for_check);			# перебор служебного хэша с поиском приблизительности 
  }  
 
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "ordinal", $part_of_speech_for_check);			# перебор служебного хэша с поиском порядковости 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "collective", $part_of_speech_for_check);	# перебор служебного хэша с поиском собирательности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "divis", $part_of_speech_for_check);	# перебор с поиском разделительности
			}
		}
    }
 
 &clean_num_spro;
 &hash_result_adding;
 
				#======================================
				# прилагательное
 
		$part_of_speech_for_check = "ADJ";								# переменная с идентификатором части речи
		($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check,, 0];			# помещение исходной формы в служебный хэш
		$temporary_array{$word} = 1;

		#-------------------
		# клитики (ADJ)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }   	

 		#-------------------
		# сказуемость (ADJ)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "predicative", $part_of_speech_for_check);		# перебор служебного хэша с поиском сказуемости 
  }

		#-------------------
		# неличная принадлежность (ADJ)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "imp_possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }

 		#-------------------
		# падеж (ADJ)		
  
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);			# перебор служебного хэша с поиском падежа 
  }

 		#-------------------
		# принадлежность (ADJ)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive2", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности2 
  }

		#-------------------
		# число (ADJ)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  } 

   		#-------------------
		# степень сравнения (ADJ)		
  
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "compar", $part_of_speech_for_check);			# перебор служебного хэша с поиском сравнительности 
  }
  
 						# --------
						# превосходная степень superlative SUPL, уменьшительная степень
						# --------	

 &hash_result_adding;
 
 
				#======================================
				# глагол
 
		$part_of_speech_for_check = "V";								# переменная с идентификатором части речи

		#-=-=-=-=-=-=-=-=-=-
		# деепричастие (V)		
		
		$limit_to_respect = "GER";

		($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];			# помещение исходной формы в служебный хэш
		$temporary_array{$word} = 1;


		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    } 

		#-------------------
		# сравнение (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "compar", $part_of_speech_for_check);			# перебор служебного хэша с поиском сравнительности 
  }

		#-------------------
		# аффикс деепричастия (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "gerund", $part_of_speech_for_check);			# поиск аффикса деепричастия
  }

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "gerund2", $part_of_speech_for_check);			# поиск аффикса деепричастия
  }

		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
  
		#-------------------
		# отрицание (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "neg", $part_of_speech_for_check);			# перебор служебного хэша с поиском отрицания 
  }	
  
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  
    
 &clean_verb($limit_to_respect);  
 &hash_result_adding;
 
 

		#-=-=-=-=-=-=-=-=-=-
		# изъявительное наклонение (V)	

  ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;


	#---+---+---+---+---+---+
	# настоящее время, прошедшее определённое (V)	

		
		#-------------------
		# клитики (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }									# предположительность не сочетается с основой глагола,
										# поэтому проверки по словарю основ не должно делаться ($pos = "")
		
		#-------------------
		# лицо (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "person", $part_of_speech_for_check);			# перебор служебного хэша с поиском лица 
  }

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "person2", $part_of_speech_for_check);			# перебор служебного хэша с поиском лица 
  }
		
		#-------------------
		# время (V)		

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "tense_pres", $part_of_speech_for_check);			# перебор служебного хэша с поиском времени 
  }
		
		#-------------------
		# отрицание (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "neg", $part_of_speech_for_check);			# перебор служебного хэша с поиском отрицания 
  }		
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  } 

		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
 
 &hash_result_adding;
 
 	#---+---+---+---+---+---+
	# прошедшее неопределённое (V)	
	
	$limit_to_respect = "PST.INDF";
 
   ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
 
		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    } 
    
		#-------------------
		# уподобление (V)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "assim", $part_of_speech_for_check);		# перебор служебного хэша с поиском уподобления 
  }      

 		#-------------------
		# число (V)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }  
  
		#-------------------
		# неличная принадлежность (V)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "imp_possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }  
  
 		#-------------------
		# падеж (V)		
  
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);			# перебор служебного хэша с поиском падежа 
  }    
  
 		#-------------------
		# принадлежность (V)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  } 
  
 		#-------------------
		# число (V)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }   

		#-------------------
		# время (V)		

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "tense_pst_indf", $part_of_speech_for_check);			# перебор служебного хэша с поиском времени 
  }

		#-------------------
		# отрицание (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "neg", $part_of_speech_for_check);			# перебор служебного хэша с поиском отрицания 
  }		
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  } 

		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
  
 &clean_verb($limit_to_respect);
 &hash_result_adding;
 
 
 	#---+---+---+---+---+---+
	# будущее неопределённое (V)	
	
	$limit_to_respect = "FUT.INDF";
 
   ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
  

		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    } 
 
 		#-------------------
		# лицо (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "person", $part_of_speech_for_check);			# перебор служебного хэша с поиском лица 
  }
    
		#-------------------
		# уподобление (V)		

foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "assim", $part_of_speech_for_check);		# перебор служебного хэша с поиском уподобления 
  }        

		#-------------------
		# время (V)		

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "tense_fut_indf", $part_of_speech_for_check);			# перебор служебного хэша с поиском времени 
  }

		#-------------------
		# отрицание (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "neg", $part_of_speech_for_check);			# перебор служебного хэша с поиском отрицания 
  }		
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
  
 
 &clean_verb($limit_to_respect);
 &hash_result_adding;
 
 
 	#---+---+---+---+---+---+
	# будущее определённое (V)	
	
	$limit_to_respect = "FUT.DEF";
 
   ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
  

		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }   
  
  		#-------------------
		# лицо (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "person", $part_of_speech_for_check);			# перебор служебного хэша с поиском лица 
  }

		#-------------------
		# время (V)		

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "tense_fut_def", $part_of_speech_for_check);			# перебор служебного хэша с поиском времени 
  } 
  
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  } 
  
		#-------------------
		# отрицание (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "neg", $part_of_speech_for_check);			# перебор служебного хэша с поиском отрицания 
  }		
  
		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
  
 
 &clean_verb($limit_to_respect);
 &hash_result_adding;
 
 
		#-=-=-=-=-=-=-=-=-=-
		# условное наклонение (V)	
		
		$limit_to_respect = "COND";

  ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;

		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }   
  
 		#-------------------
		# число (V)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }  
  
 		#-------------------
		# принадлежность (V)		
 
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "possessive", $part_of_speech_for_check);		# перебор служебного хэша с поиском принадлежности 
  }  
  
		#-------------------
		# наклонение (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "mood", $part_of_speech_for_check);				# перебор служебного хэша с поиском наклонения 
  }  
  
		#-------------------
		# отрицание (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "neg", $part_of_speech_for_check);			# перебор служебного хэша с поиском отрицания 
  }	
  	
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  } 


 &clean_verb($limit_to_respect);
 &hash_result_adding;
 
 
		#-=-=-=-=-=-=-=-=-=-
		# желательное наклонение (V)	

  ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
  
		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    } 
    
		#-------------------
		# лицо (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "person", $part_of_speech_for_check);			# перебор служебного хэша с поиском лица 
  }  
  
		#-------------------
		# наклонение (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "mood", $part_of_speech_for_check);				# перебор служебного хэша с поиском наклонения 
  }  
	
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  } 

 &hash_result_adding;
 
 
		#-=-=-=-=-=-=-=-=-=-
		# инфинитив (V)	
		
		$limit_to_respect = "INF";

  ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
  
		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }   
  
		#-------------------
		# инфинитив (V)  

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "infinitive", $part_of_speech_for_check);				# перебор служебного хэша с поиском инфинитива 
  }    
  
		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
 
 &clean_verb($limit_to_respect); 
 &hash_result_adding;
 
 
		#-=-=-=-=-=-=-=-=-=-
		# имя действия (V)	
		
		$limit_to_respect = "SUP";

  ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
  
		#-------------------
		# клитики (V)
		
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "uncert", $part_of_speech_for_check);			# перебор служебного хэша с поиском неуверенности 
		if ($io_category == 0) {
		  $io_category = affix_check($temp_form, "undef", $part_of_speech_for_check);	# перебор служебного хэша с поиском предположительности 
			if ($io_category == 0) {
			  $io_category = affix_check($temp_form, "interrogative", $part_of_speech_for_check);	# перебор с поиском вопроса
			}
		}
    }   

 		#-------------------
		# падеж (V)		
  
  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "casus", $part_of_speech_for_check);			# перебор служебного хэша с поиском падежа 
  }

		#-------------------
		# число (V)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  }  

		#-------------------
		# имя действия (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "supin", $part_of_speech_for_check);			# перебор служебного хэша с поиском имени действия 
  }		
  
		#-------------------
		# залог (V)

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  }  

 foreach $temp_form (keys %temporary_array) {											# перебор служебного хэша с поиском аффикса залога
 	$io_category = affix_check($temp_form, "genus", $part_of_speech_for_check);			# поиск аффиксов залога 
  } 

		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  
  
  
 &clean_verb($limit_to_respect);
 &hash_result_adding;
 
 
		#-=-=-=-=-=-=-=-=-=-
		# просьба (V)	
		
		$limit_to_respect = "clit.REQUEST";

  ($temporary_result)->{$word} = ["",  "", $part_of_speech_for_check, 0];					# помещение исходной формы в служебный хэш
  $temporary_array{$word} = 1;
  
		#-------------------
		# просьба (V)

 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "request", $part_of_speech_for_check);			# перебор служебного хэша с поиском просьбы
  }	
  
 		#-------------------
		# число (V)		
  
  foreach $temp_form (keys %temporary_array) {
 	$io_category = affix_check($temp_form, "pluralis", $part_of_speech_for_check);			# перебор служебного хэша с поиском числа 
  } 
  
		#-------------------
		# лицо (V)

  foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "person", $part_of_speech_for_check);			# перебор служебного хэша с поиском лица 
  }  
		#-------------------
		# непериодическое действие (V)
	
 foreach $temp_form (keys %temporary_array) {		
 	$io_category = affix_check($temp_form, "acyclic", $part_of_speech_for_check);			# перебор служебного хэша с поиском непериодического действия 
  }  


 &clean_verb($limit_to_respect);
 &hash_result_adding;
  
  
 
@analysis_results_formed = &extract_analysis;

return (@analysis_results_formed);
	
}


dbmclose (%subs_bash_nat);						# отключаются словари
dbmclose (%subs_rus_adop);
dbmclose (%verb);
dbmclose (%adj);
dbmclose (%num);
dbmclose (%spro);
dbmclose (%part);
dbmclose (%intj);
dbmclose (%post);
dbmclose (%conj);



		#====================================
		# подпрограммы
		#====================================

		
#------------------------
# подпрограммы парсинга
		
		
sub parse_uncert {								# подпрограмма проверки неуверенности
my ($form) = @_;
@res_parsing = parse_affix($form, "clit_uncertainty", 2);
	return (@res_parsing);
}
		
sub parse_undefinit {							# подпрограмма проверки предположительности
my ($form) = @_;
@res_parsing = parse_affix($form, "clit_undefinit", 3);
	return (@res_parsing);
}

sub parse_interrogative {						# подпрограмма проверки вопроса
my ($form) = @_;
@res_parsing = parse_affix($form, "clit_interrogative", 5, 2);
	return (@res_parsing);
}

sub parse_request {								# подпрограмма проверки просьбы
my ($form) = @_;
@res_parsing = parse_affix($form, "clit_request", 4, 2);
	return (@res_parsing);
}

sub parse_predicative {							# подпрограмма проверки сказуемости
my ($form) = @_;
@res_parsing = parse_affix($form, "predicative", 5, 3);
	return (@res_parsing);
}

sub parse_possessive {							# подпрограмма проверки принадлежности
my ($form) = @_;
@res_parsing = parse_affix($form, "possessive", 4, 3, 2, 1);
	return (@res_parsing);
}

sub parse_possessive2 {							# подпрограмма проверки принадлежности2
my ($form) = @_;
@res_parsing = parse_affix($form, "possessive", 1);
	return (@res_parsing);
}

sub parse_imp_possessive {							# подпрограмма проверки принадлежности
my ($form) = @_;
@res_parsing = parse_affix($form, "imp_possessive", 4);
	return (@res_parsing);
}

sub parse_casus {								# подпрограмма проверки падежа
my ($form) = @_;
@res_parsing = parse_affix($form, "casus", 3, 2, 1);
	return (@res_parsing);
}

sub parse_pluralis {							# подпрограмма проверки числа
my ($form) = @_;
@res_parsing = parse_affix($form, "pluralis", 3);
	return (@res_parsing);
}

sub parse_subs_derivation {						# подпрограмма проверки словообразовательного аффикса субстантива
my ($form) = @_;
@res_parsing = parse_affix($form, "subst_derivation", 3);
	return (@res_parsing);
}

sub parse_subs_derivation_agens {				# подпрограмма проверки словообразовательного аффикса субстантива
my ($form) = @_;
@res_parsing = parse_affix($form, "subst_derivation_agens", 2);
	return (@res_parsing);
}

sub parse_assim {				# подпрограмма проверки уподобления
my ($form) = @_;
@res_parsing = parse_affix($form, "assimilation", 3);
	return (@res_parsing);
}

sub parse_distinctive {								# подпрограмма проверки выделительности
my ($form) = @_;
@res_parsing = parse_affix($form, "distinctive", 3, 2);
	return (@res_parsing);	
}	

sub parse_distinctive2 {								# подпрограмма проверки выделительности
my ($form) = @_;
@res_parsing = parse_affix($form, "distinctive", 2);
	return (@res_parsing);	
}	

sub parse_ordinal {								# подпрограмма проверки порядковости
my ($form) = @_;
@res_parsing = parse_affix($form, "ordinality", 4, 3);
	return (@res_parsing);	
}
	
sub parse_collective {							# подпрограмма проверки собирательности
my ($form) = @_;
@res_parsing = parse_affix($form, "collective", 2);
	return (@res_parsing);	
}

sub parse_approx {								# подпрограмма проверки приблизительности
my ($form) = @_;
@res_parsing = parse_affix($form, "approx", 5, 3);
	return (@res_parsing);	
}

sub parse_divis {								# подпрограмма проверки разделительности
my ($form) = @_;
@res_parsing = parse_affix($form, "divis", 4, 3, 2);
	return (@res_parsing);	
}

sub parse_compar {								# подпрограмма проверки сравнительной степени

						# чередование конечных согласных основы!

my ($form) = @_;
@res_parsing = parse_affix($form, "compar", 4, 3);
	return (@res_parsing);	
}

sub parse_acyclic {								# подпрограмма проверки непериодического действия
my ($form) = @_;
@res_parsing = parse_affix($form, "acyclic", 5, 4);
	return (@res_parsing);
}

sub parse_gerund {								# подпрограмма проверки деепричастия
my ($form) = @_;
@res_parsing = parse_affix($form, "gerund", 7, 5, 4, 3, 2, 1);
	return (@res_parsing);
}

sub parse_gerund2 {								# подпрограмма проверки деепричастия
my ($form) = @_;
@res_parsing = parse_affix($form, "gerund", 1);
	return (@res_parsing);
}

sub parse_genus {								# подпрограмма проверки залога
my ($form) = @_;
@res_parsing = parse_affix($form, "genus", 3, 2, 1);
	return (@res_parsing);
}

sub parse_negation {							# подпрограмма проверки отрицания
my ($form) = @_;
@res_parsing = parse_affix($form, "negation", 3, 2);
	return (@res_parsing);
}

sub parse_person {								# подпрограмма проверки лица
my ($form) = @_;
@res_parsing = parse_affix($form, "person", 5, 3, 2, 1);
	return (@res_parsing);
}

sub parse_person2 {								# подпрограмма проверки лица
my ($form) = @_;
@res_parsing = parse_affix($form, "person", 1);
	return (@res_parsing);
}

sub parse_tense_pres {							# подпрограмма настоящее и прошедшее определённое время
my ($form) = @_;
@res_parsing = parse_affix($form, "tense_pres", 2, 1);
	return (@res_parsing);
}

sub parse_tense_pst_indf {						# подпрограмма прошедшее неопределённое время
my ($form) = @_;
@res_parsing = parse_affix($form, "tense_pst_indf", 3);
	return (@res_parsing);
}

sub parse_tense_fut_indf {							# подпрограмма будущее неопределённое время
my ($form) = @_;
@res_parsing = parse_affix($form, "tense_fut_indf", 3, 2, 1);
	return (@res_parsing);
}
	
sub parse_tense_fut_def {							# подпрограмма будущее определённое время
my ($form) = @_;
@res_parsing = parse_affix($form, "tense_fut_def", 5, 4);
	return (@res_parsing);
}

sub parse_mood {							# подпрограмма проверки наклонения
my ($form) = @_;
@res_parsing = parse_affix($form, "mood", 5, 3, 2);
	return (@res_parsing);
}
	
sub parse_infinitive {							# подпрограмма проверки инфинитива
my ($form) = @_;
@res_parsing = parse_affix($form, "infinitive", 4, 3);
	return (@res_parsing);
}

sub parse_supin {
my ($form) = @_;
@res_parsing = parse_affix($form, "supin", 2, 1);
	return (@res_parsing);		
}

#------------------------
# основная подпрограмма обработки аффикса

sub parse_affix {
@affix_set = @_;
$form_basis = shift(@affix_set);
$db_affix_name = shift(@affix_set);

	 $flag_categ = 0;

foreach $num_of_letters (@affix_set) {
 $aff = substr($form_basis, -$num_of_letters, $num_of_letters);
  $source_length = length($form_basis);	
  $basis_len = substr($form_basis, 0, $source_length-$num_of_letters);
 next if (2 > length($basis_len));
 
 if (defined ${$db_affix_name}{$aff}) {
	 $flag_categ = 1;
	 $affix_letters = $num_of_letters;
	 last;
 }
}

if ($flag_categ == 1) {
	$categ_io = 1;
	$aff_length_categ = $affix_letters;
	$categ_value = ${$db_affix_name}{$aff};
	}
else {
	$categ_io = 0;
	$aff_length_categ = 0;
	$categ_value = "";
	$aff = "";
	}
	
my @retarr = ($categ_io, $aff_length_categ, $categ_value, $aff);	
	return (@retarr);
}

#------------------------
# словарные подпрограммы

sub compar_dict_subs_all {
my ($subforcompar) = @_;
 if (compar_dict_subs_bash_nat($subforcompar)) {
	return (1);
			}
 else {if (compar_dict_subs_rus_adop($subforcompar)) {
	return (1);
			}
		else {return (0);}}
}

sub compar_dict_subs_bash_nat {							# подпрограмма сравнения со словарём существительных
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);							# сброс флага unicode
	return (1) if (defined $subs_bash_nat{$subforcompar});	# проверка слова по словарю существительных
0; 
	}
	
sub compar_dict_subs_rus_adop {							# подпрограмма сравнения со словарём существительных
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);							# сброс флага unicode
	return (1) if (defined $subs_rus_adop{$subforcompar});	# проверка слова по словарю существительных
0; 
	}	

sub compar_dict_verb {							# подпрограмма сравнения со словарём основ глагола
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $verb{$subforcompar});	# проверка слова по словарю основ глагола
0; 
	}

sub compar_dict_spro {							# подпрограмма сравнения со словарём местоимений
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $spro{$subforcompar});	# проверка слова по словарю местоимений
0; 
	}

sub compar_dict_num {							# подпрограмма сравнения со словарём числительных
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $num{$subforcompar});	# проверка слова по словарю числительных
0; 
	}

sub compar_dict_adj {							# подпрограмма сравнения со словарём адъективных основ
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $adj{$subforcompar});	# проверка слова по словарю адъективных основ
0; 
	}

sub compar_dict_part {							# подпрограмма сравнения со словарём частиц
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $part{$subforcompar});	# проверка слова по словарю частиц
0; 
	}
	
sub compar_dict_intj {							# подпрограмма сравнения со словарём междометий
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $intj{$subforcompar});	# проверка слова по словарю междометий
0; 
	}

sub compar_dict_post {							# подпрограмма сравнения со словарём послелогов
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $post{$subforcompar});	# проверка слова по словарю послелогов
0; 
	}

sub compar_dict_conj {							# подпрограмма сравнения со словарём союзов
	my ($subforcompar) = @_;
	$subforcompar =~ s/`//g;
	utf8::encode($subforcompar);					# сброс флага unicode
	return (1) if (defined $conj{$subforcompar});	# проверка слова по словарю союзов
0; 
	}
	
sub affix_check {
($form_for_check, $category_to_check, $pos_to_check) = @_;

if ($category_to_check eq "uncert") {@category_parsed = parse_uncert($form_for_check);}					# неуверенность
if ($category_to_check eq "undef") {@category_parsed = parse_undefinit($form_for_check);}				# предположительность
if ($category_to_check eq "interrogative") {@category_parsed = parse_interrogative($form_for_check);}			# вопрос
if ($category_to_check eq "request") {@category_parsed = parse_request($form_for_check);}				# просьба

if ($category_to_check eq "predicative") {@category_parsed = parse_predicative($form_for_check);}		# сказуемость
if ($category_to_check eq "possessive") {@category_parsed = parse_possessive($form_for_check);}			# принадлежность
if ($category_to_check eq "possessive2") {@category_parsed = parse_possessive2($form_for_check);}		# принадлежность2
if ($category_to_check eq "imp_possessive") {@category_parsed = parse_imp_possessive($form_for_check);}		# неличная принадлежность
if ($category_to_check eq "casus") {@category_parsed = parse_casus($form_for_check);}					# падеж
if ($category_to_check eq "pluralis") {@category_parsed = parse_pluralis($form_for_check);}				# число
if ($category_to_check eq "subst_deriv") {@category_parsed = parse_subs_derivation($form_for_check);}			# деривация на -лыҡ
if ($category_to_check eq "subst_deriv_agens") {@category_parsed = parse_subs_derivation_agens($form_for_check);}	# деривация на -сы
if ($category_to_check eq "assim") {@category_parsed = parse_assim($form_for_check);}					# уподобление

if ($category_to_check eq "distinctive") {@category_parsed = parse_distinctive($form_for_check);}			# выделительность
if ($category_to_check eq "distinctive2") {@category_parsed = parse_distinctive2($form_for_check);}			# выделительность
if ($category_to_check eq "ordinal") {@category_parsed = parse_ordinal($form_for_check);}			# порядковость
if ($category_to_check eq "collective") {@category_parsed = parse_collective($form_for_check);}			# собирательность
if ($category_to_check eq "divis") {@category_parsed = parse_divis($form_for_check);}				# разделительность
if ($category_to_check eq "approx") {@category_parsed = parse_approx($form_for_check);}				# приблизительность

if ($category_to_check eq "compar") {@category_parsed = parse_compar($form_for_check);}				# сравнительная степень
if ($category_to_check eq "acyclic") {@category_parsed = parse_acyclic($form_for_check);}			# непериодическое действие

if ($category_to_check eq "gerund") {@category_parsed = parse_gerund($form_for_check);}				# деепричастие
if ($category_to_check eq "gerund2") {@category_parsed = parse_gerund2($form_for_check);}				# деепричастие

if ($category_to_check eq "genus") {@category_parsed = parse_genus($form_for_check);}				# залог
if ($category_to_check eq "neg") {@category_parsed = parse_negation($form_for_check);}				# отрицание
if ($category_to_check eq "person") {@category_parsed = parse_person($form_for_check);}				# лицо
if ($category_to_check eq "person2") {@category_parsed = parse_person2($form_for_check);}				# лицо2
if ($category_to_check eq "tense_pres") {@category_parsed = parse_tense_pres($form_for_check);}			# настоящее и прошедшее определённое время
if ($category_to_check eq "tense_pst_indf") {@category_parsed = parse_tense_pst_indf($form_for_check);}		# прошедшее неопределённое время
if ($category_to_check eq "tense_fut_indf") {@category_parsed = parse_tense_fut_indf($form_for_check);}		# будущее неопределённое время
if ($category_to_check eq "tense_fut_def") {@category_parsed = parse_tense_fut_def($form_for_check);}		# будущее определённое время
if ($category_to_check eq "mood") {@category_parsed = parse_mood($form_for_check);}				# наклонение

if ($category_to_check eq "infinitive") {@category_parsed = parse_infinitive($form_for_check);}			# инфинитив
if ($category_to_check eq "supin") {@category_parsed = parse_supin($form_for_check);}				# имя действия



	$io = $category_parsed[0];				# помещение в переменную ответа функции о найденном аффиксе;
								# 0 - аффикс не найден, 1 - найден
	
	if ($io == 1) {
	  $category_aff_count = $category_parsed[1];		# количество знаков в аффиксе
	  $category_value = $category_parsed[2];		# значение предположительности	
	  $category_aff_form = $category_parsed[3];		# аффикс	
	  
	  $short_cuted_form = substr($form_for_check, 0, -$category_aff_count);		# вычленение основы без найденного аффикса
	  
  
	  if ($pos_to_check eq "S") {									# если мы проверяем существительное, то...
	     if (compar_dict_subs_all($short_cuted_form)) {						# если основа нашлась в словаре существительных
		   $prev_affix = $temporary_result->{$form_for_check}->[0];				# помещаем разбор во временный хэш разборов
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;	# если до этого никаких аффиксов не находили, формируем отчёт
			 $prev_value = $temporary_result->{$form_for_check}->[2];			# помещаем отчёт в многомерный хэш
			 $category_value =  $category_value.",".$prev_value;				# формируем ряд мор. категорий
			 }
			 $weight = 3;									# вес разбора 3, так как в словаре нашлась основа
		}
		else {
		   if ($category_to_check eq "subst_deriv") {
			 if (compar_dict_adj($short_cuted_form)) {
				$prev_affix = $temporary_result->{$form_for_check}->[0];
					if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
					$prev_value = $temporary_result->{$form_for_check}->[2];
					$category_value =  $category_value.",".$prev_value;
					}
			 $weight = 3;
			}
		  }
		  else {		
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 $weight = $temporary_result->{$form_for_check}->[3];
			 if ($weight < 2) {$weight++}
			 
				# 3 - найдена основа
				# 2 - найдено больше 1 аффикса, но основа не найдена
				# 1 - найден 1 аффикс, но основа не найдена
				# 0 - не найдено ни аффикса, ни основы
			 
			 }
			 else {$weight = 1}
		   }
		}
	}	
		  if ($pos_to_check eq "SPRO") {
	     if (compar_dict_spro($short_cuted_form)) {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 }
			 $weight = 3;
		}
		else {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 $weight = $temporary_result->{$form_for_check}->[3];
			 if ($weight < 2) {$weight++}
			 }
			 else {$weight = 1}
		}
		  
		  }		  
		  if ($pos_to_check eq "NUM") {
	     if (compar_dict_num($short_cuted_form)) {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 }
			 $weight = 3;
	
		}
		else {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 $weight = $temporary_result->{$form_for_check}->[3];
			 if ($weight < 2) {$weight++}if ($category_to_check eq "imp_possessive") {@category_parsed = parse_imp_possessive($form_for_check);}	# неличная принадлежность
			 }
			 else {$weight = 1}
		}
		  
		  }
		  if ($pos_to_check eq "ADJ") {
	     if (compar_dict_adj($short_cuted_form)) {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 }
			 $weight = 3;
	
		}
		else {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 $weight = $temporary_result->{$form_for_check}->[3];
			 if ($weight < 2) {$weight++}
			 }
			 else {$weight = 1}
		}
		  
		  }
		  if ($pos_to_check eq "V") {
		     if (compar_dict_verb($short_cuted_form)) {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 }
			 $weight = 3;
	
		}
		else {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 $weight = $temporary_result->{$form_for_check}->[3];
			 if ($weight < 2) {$weight++}
			 }
			 else {$weight = 1}
		}
		  }
		  
		  if ($pos_to_check eq "") {
		   $prev_affix = $temporary_result->{$form_for_check}->[0];
		     if ($prev_affix ne "") {$category_aff_form = $category_aff_form."+".$prev_affix;
			 $prev_value = $temporary_result->{$form_for_check}->[2];
			 $category_value =  $category_value.",".$prev_value;
			 $weight = $temporary_result->{$form_for_check}->[3];
			 if ($weight < 2) {$weight++}
			 }
			 else {$weight = 1}
		  }
		  
		 
		 if (defined $temporary_array{$short_cuted_form}) {
		 while (defined $temporary_array{$short_cuted_form}) {$short_cuted_form = $short_cuted_form."`";}
		}
		
#		print OUTPUTF "*$short_cuted_form $pos_to_check\n";		# элемент дебага

			  ($temporary_result)->{$short_cuted_form} = [$category_aff_form, $pos_to_check, $category_value, $weight];	
			  $temporary_array{$short_cuted_form} = 1;
			  
			  
			  
  }
	
   return ($io);	
 
}		

sub hash_result_adding {						# слияние служебного и основного хэшей 
	foreach $key_word (keys %temporary_array) {
	
	  $temp_aff_form = $temporary_result->{$key_word}->[0];
	  $temp_pos = $temporary_result->{$key_word}->[1];
	  $temp_category = $temporary_result->{$key_word}->[2];
	  $temp_weight = $temporary_result->{$key_word}->[3];
		if (defined $analysis_array{$key_word}) {
		 while (defined $analysis_array{$key_word}) {$key_word = $key_word."`";}
		}
		
		  ($analysis_result)->{$key_word} = [$temp_aff_form, $temp_pos, $temp_category, $temp_weight];	
		  $analysis_array{$key_word} = '1';
	}
	
	%temporary_result = ();															# обнуление служебного хэша	
	%temporary_array = ();
}

sub clean_num_spro {
	foreach $key_word (keys %temporary_array) {
	  $temp_weight = $temporary_result->{$key_word}->[3];
		if ($temp_weight < 3) {delete($temporary_array{$key_word});}
	}
	
# местоимения и числительные - это закрытые классы и если среди них основа не найдена, то разбор неверен
	
}


sub patch_spro {
	$sprfl1 = 0;
	$sprfl2 = 0;
	foreach $key_word (keys %temporary_array) {
	  if ($key_word eq "ми") {$sprfl1 = 1;}
	  if ($key_word eq "мин") {$sprfl2 = 1;} # |һин
	}
	
	if ($sprfl1 == 1) { 
		if ($sprfl2 == 1) {
		  foreach $key_word (keys %temporary_array) {
			  $key_wordsh = $key_word;
			  $key_wordsh =~ s/`//g;
			if ($key_wordsh eq "ми") {delete($temporary_array{$key_word});}
	}
			}
			}  

	$sprfl1 = 0;
	$sprfl2 = 0;
	foreach $key_word (keys %temporary_array) {
	  if ($key_word eq "һи") {$sprfl1 = 1;}
	  if ($key_word eq "һин") {$sprfl2 = 1;} # |һин
	}
	
	if ($sprfl1 == 1) { 
		if ($sprfl2 == 1) {
		  foreach $key_word (keys %temporary_array) {
			  $key_wordsh = $key_word;
			  $key_wordsh =~ s/`//g;
			if ($key_wordsh eq "һи") {delete($temporary_array{$key_word});}
	}
			}
			} 

# удаление паразитических разборов в проходах по местоимению
	
}

sub global_patch {
if ($word eq "уға") {
		  ($analysis_result)->{"ул"} = ["ға", "SPRO", "DAT", 3];	
		  $analysis_array{"ул"} = '1';
	} 

if ($word eq "инең") {
		  ($analysis_result)->{"и"} = ["не+ң", "V", "PST.DEF,2SG", 3];	
		  $analysis_array{"и"} = '1';
	}

}

sub clean_verb {
	my ($verb_limit) = @_;
	
	
	foreach $key_word (keys %temporary_array) {
	  $flag_limit = 0;
	  $temp_value = $temporary_result->{$key_word}->[2];
	  
	  if ($temp_value =~ m/$verb_limit/) {$flag_limit =1;}
	  if ($flag_limit == 0) {delete($temporary_array{$key_word});}
	}
	
# удаление паразитических разборов в проходах по глагольным временам
	
}



sub define_weight_flags {							# подпрограмма определения веса разборов
$weight_flag = 0;
  foreach $result_word (keys %analysis_array) {
	$analysis_weight = $analysis_result->{$result_word}->[3];	 
	  if ($analysis_weight == 1) {
		if ($weight_flag == 0) {$weight_flag = 1}
		if ($weight_flag == 20) {$weight_flag = 21}
		if ($weight_flag == 30) {$weight_flag = 31}
	  }
	  if ($analysis_weight == 2) {
		if ($weight_flag == 0) {$weight_flag = 20}
		if ($weight_flag == 1) {$weight_flag = 21}
		if ($weight_flag == 30) {$weight_flag = 32}
		if ($weight_flag == 31) {$weight_flag = 32}
	  }
	  if ($analysis_weight == 3) {
		if ($weight_flag == 0) {$weight_flag = 30}
		if ($weight_flag == 1) {$weight_flag = 31}
		if ($weight_flag == 20) {$weight_flag = 32}
		if ($weight_flag == 21) {$weight_flag = 32}
	  }
  }

	return ($weight_flag); 	  
	  
}

sub extract_analysis {
%result_clean = ();
@results_f = ();
	
	  $weight_flag = &define_weight_flags;
	  $null_flag = 0;
 
  foreach $result_word (keys %analysis_array) {

	  $result_weight = $analysis_result->{$result_word}->[3];

	  next if ($result_weight == 0 && $weight_flag != 0);
	  next if ($result_weight == 0 && $null_flag == 1);
	  next if ($result_weight == 1 && $weight_flag != 1);
	  next if ($result_weight == 2 && $weight_flag == 32);
	  
	  if ($null_flag == 0) {$null_flag = 1}

	  $result_aff_form = $analysis_result->{$result_word}->[0];
	  $result_pos = $analysis_result->{$result_word}->[1];
	  $result_category = $analysis_result->{$result_word}->[2];
 
if ($result_aff_form eq "") {$result_aff_form = "Ø"}
if ($result_pos =~ /POST|INTJ|PART|CONJ/) {$result_formed = "$result_word=$result_pos"; $result_translation = "1";} 
else {

if ($result_category eq "") {
		if ($result_pos eq "S") {$result_category = "NOM,SG"}
		if ($result_pos eq "ADJ") {$result_category = "NOM,SG"}
		if ($result_pos eq "SPRO") {$result_category = "NOM"}
		if ($result_pos eq "NUM") {$result_category = "NOM"}
		if ($result_pos eq "V") {$result_category = "IMP,2SG"}
	  }
	  
	 # если в существительном нет падежа - NOM, числа - SG
	 # если в глаголе нет аффиксов, кроме лица - IMP
	 # если 32 и второй разбор с 1 буквой в основе (яҙам{я?+ҙа+м=S=POSS,1SG,LOC|яҙ+а+м=V=1SG,PRES}) то отсекать


if ($result_weight == 0) {$result_word = $result_word."??";
						$result_formed = $result_word;
	}
else {
	if ($result_weight == 1) {$result_word = $result_word."?"; $result_translation = "?";}
	if ($result_weight == 2) {$result_word = $result_word."?"; $result_translation = "?";}
	
	if ($result_weight == 3) {
	  $result_word =~ s/`//g;
	  utf8::encode($result_word);
		if ($result_pos eq "S") {if (defined $subs_bash_nat{$result_word}) {$result_translation = $subs_bash_nat{$result_word};} 
		                            else {if (defined $subs_rus_adop{$result_word}) {$result_translation = $subs_rus_adop{$result_word};}
		                             else {$result_translation = $adj{$result_word};
									 }
		                            }
		                           }
		if ($result_pos eq "ADJ") {$result_translation = $adj{$result_word};}
		if ($result_pos eq "SPRO") {$result_translation = $spro{$result_word};}
		if ($result_pos eq "NUM") {$result_translation = $num{$result_word};}
		if ($result_pos eq "V") {$result_translation = $verb{$result_word};}
		
		if ($result_translation =~ /\|/) {utf8::decode($result_translation); $result_translation =~ s/\|/║/g;}
	
	}
	
		utf8::decode($result_aff_form);
		utf8::decode($result_word);
		utf8::decode($result_translation);
		$result_formed = "$result_word+$result_aff_form=\"$result_translation\"=$result_pos=$result_category";
	} 
  }
  
	$result_formed =~ s/`//g;
	
	next if ($result_translation eq "");
	$result_clean{$result_formed} = '1';

  }
  
  $fl_s_adj = 0;
  $adj_clear = "";
  
  foreach $result_formed (keys %result_clean) {
	  if ($result_formed =~ /\?/) {
		  if ($result_formed =~ /ADJ/) {
			  $adj_clear = $result_formed;
			  delete($result_clean{$adj_clear});
		  }
		}
	  }
	  
	  
  
  foreach $result_formed (keys %result_clean) {push(@results_f, $result_formed);}
  
return (@results_f);
}

