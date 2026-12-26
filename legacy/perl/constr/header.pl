
use utf8;
use CGI qw(param);

$string = param('word-to-parse') ? param('word-to-parse') : 'none';
utf8::decode($string);

print "Content-type: text/html; charset=utf-8\n\n";
open (HEADER, "/home/tim/www/lcph/header.dat");
my @header = <HEADER>;
my $header_var = join("", @header);
utf8::decode($header_var);
$header_var =~ s/Һаумы, донъя!/Морфологический анализатор/;

open (JSCRIPT, "/home/tim/www/lcph/script_board");
my @jscript = <JSCRIPT>;
my $jscript_var = join("", @jscript);
utf8::decode($jscript_var);

$header_var =~ s/<\/HEAD>/$jscript_var<\/HEAD>/;

print $header_var;



if ($string eq 'none') { 
	

$printout = "<p>Введите слово для анализа.</p>";

} 

else {
	
$string =~ s/\s//g;
$string =~ s/\s{2,}/ /g;
$string =~ s/\d//g;
$string =~ s/[A-Za-z]//g;
$string =~ s/\.|,|!|\?|:|;|\(|\)|\*|—|<.+?>|&.+?;|"|«|»| - |#|…|№|€|•|„|“|”|‘|’|\+|=|_|~|`|\||\[|\]|'//g;

# разбор
