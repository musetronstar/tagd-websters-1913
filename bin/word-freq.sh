#!/bin/bash

grep -h '_has definition' * | sed 's/_has definition = \"//g' | sed 's/\"$//g' | tr '[:punct:]' ' ' | tr '[:upper:]' '[:lower:]' | tr '[:space:]' "\n"  | sort | uniq -c | sort -nr
