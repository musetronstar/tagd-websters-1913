#!/usr/bin/perl

use strict;
use warnings;

my $letter = '';
my $last_word = '';
my $sense_count = 0;
my $opted_container = 'OPTED';

my %tok_freqs;
my %word_freqs;
my %pos_freqs;

print "%% _ignore_duplicates 1;\n";
print "%% _context OPTED;\n";
print "\n";

while (<>) {
	if ( /<P><B>([^<]+)<\/B>[^<]*<I>([^<]*)<\/I>\)?\s?([^<]+)<\/P>/ ) {
		my $word = $1;
		$word_freqs{$word}++;

		my $pos = $2;
		$pos_freqs{$pos}++;

		my $def = $3;

		my $ltr = uc(substr($word, 0, 1));
		if ( $ltr =~ /[A-Z]/ and $ltr ne $letter ) {
			$letter = $ltr;
			print "-*** letter $letter ***-\n\n";
			$opted_container = "OPTED:$letter";
		}

		$sense_count = $word_freqs{$word} - 1;

		$word =~ s/\"/\\\"/g;
		$word =~ s/\s/_/g;

		print ">> \"OPTED:$word:$sense_count\" defined_in $opted_container\n";
		print "represents word = \"$word\"\n";

		if ( $pos ) {
			print "categorized_as part_of_speech = \"$pos\"\n";
		}

		$def =~ s/\"/\\\"/g;
		my $ex;

		if ( $def =~ m/^(.*)\s+--\s+(.*)$/ ) {
			$def = $1;
			$ex = $2;
			foreach my $tok (split / /, $def) {
				if (exists($tok_freqs{$tok})) { $tok_freqs{$tok}++ }
				else { $tok_freqs{$tok} = 1 };
			}
		}

		print "_has definition = \"$def\"\n" if $def;

		if ( $ex ) { 
			$ex =~ s/\.$//g;
			if ($ex) {
				print "_has example = \"$ex\"\n";
			}
		} 

		print "\n";
		$last_word = $word;
	}
}

exit(0);

use Data::Dumper;
$Data::Dumper::Sortkeys = sub { [reverse sort keys %{$_[0]}] };
print "tok_freqs: ";
print Dumper(\%tok_freqs);
my @keys = sort { $a cmp $b } keys %tok_freqs;
foreach my $key ( @keys ) {
    printf "%-20s => %6d\n", $key, $tok_freqs{$key};
}
print "word_freqs: ";
print Dumper(\%word_freqs);
print "pos_freqs: ";
print Dumper(\%pos_freqs);

