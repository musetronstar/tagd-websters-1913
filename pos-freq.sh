#!/bin/bash

grep -h 'categorized_as part_of_speech' * | sed 's/categorized_as part_of_speech = \"//g' | sed 's/\"$//g' | sort | uniq -c | sort -nr
