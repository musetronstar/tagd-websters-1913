#!/usr/bin/perl

use strict;
use warnings;

my $FH_POS = undef;
my %pos_freqs = ();
my $FH_WORDS = undef;
my %word_freqs = ();

while (my $arg = shift @ARGV) {
	if ($arg eq "-p" || $arg eq "--pos") {
		$arg = shift @ARGV;
		if ($arg) { # fname
			print "open $arg\n";
			open $FH_POS, ">$arg" or die $!;
		} else {
			die "usage: $0 {[-o|-p] filename, ...}";
		}
	} elsif ($arg eq "-w" || $arg eq "--words") {
		$arg = shift @ARGV;
		if ($arg) { # fname
			print "open $arg\n";
			open $FH_WORDS, ">$arg" or die $!;
		} else {
			die "usage: $0 {[-o|-p] filename, ...}";
		}
	} else {
		unshift @ARGV, $arg;
		last;  # not a flags
	}
}

# tsv data in the form
# 0          1         2                  3
# word <tab> pos <tab> definition [ <tab> comment(s) ]
use constant TSV_WORD => 0;
use constant TSV_POS => 1;
use constant TSV_DEF => 2;
use constant TSV_EX => 3;

while (<>) {
	if (/<P><B>([^<]+)<\/B>[^<]*<I>([^<]*)<\/I>\)?\s?(.+)<\/P>/) {

		my $word = $1;
		my $pos = $2;
		my $def = $3;

		$word =~ s/\"/\\\"/g;

		exists $pos_freqs{$pos} and $pos_freqs{$pos}++ or $pos_freqs{$pos} = 1 if $pos and $FH_POS;

		#if ($pos =~ /^([a-z]+\.)/) {
		#	$pos = $1;
		#} else {
		#	$pos = 'u.';	# unknown
		#}

		$def =~ s/\"/\\\"/g;
		my $ex = '';

		if ( $def =~ m/^(.*)\s+--\s+(.*)$/ ) {
			$def = $1;
			$ex = $2;
		}

		$ex =~ s/\.$//g if $ex;

		if ($FH_WORDS) {
			foreach (split /[^A-Za-z0-9]+/, "$def $ex") {
				my $word = lc;
				exists $word_freqs{$word} and $word_freqs{$word}++
					or $word_freqs{$word} = 1; 
			}
		}

# word <tab> pos <tab> definition [ <tab> comment(s) ]
# trailing tab for optional `example` required by github CSV parser
		print "$word\t$pos\t$def\t$ex\n";
	} elsif (/<P>/) {
		print STDERR "malformed definition (line $.): $_\n";
	}
}

if ($FH_POS) {
	foreach my $pos ( sort { $pos_freqs{$b} <=> $pos_freqs{$a} } sort keys %pos_freqs ) {
		print $FH_POS "$pos_freqs{$pos}\t$pos\n";
	}
	close $FH_POS;
}

if ($FH_WORDS) {
	foreach my $words ( sort { $word_freqs{$b} <=> $word_freqs{$a} } sort keys %word_freqs ) {
		print $FH_WORDS "$word_freqs{$words}\t$words\n";
	}
	close $FH_WORDS;
}
