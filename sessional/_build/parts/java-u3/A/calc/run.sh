#!/bin/bash
# usage: run.sh Name  -> compiles calc/Name/Name.java, runs it, prints stdout then stderr (same order the checker joins them)
J="/c/Users/ankit/AppData/Local/Temp/claude/e42864bb4af34f1d/bc58aadb-6b23-47d4-a9f3-65e2388c01fb/scratchpad/jdk/jdk-21.0.13+9/bin"
D="/c/Users/ankit/OneDrive/Desktop/SEM5/sessional/_build/tmp/endsem/java-u3/A/calc/$1"
cd "$D" || exit 1
"$J/javac.exe" -encoding UTF-8 "$1.java" || { echo "COMPILE FAIL $1"; exit 1; }
"$J/java.exe" -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 "$1" > out.txt 2> err.txt
echo "== $1 (exit $?)"
cat out.txt
cat err.txt
