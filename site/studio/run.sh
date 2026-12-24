# sh run.sh <samples> <width> <set[:state]> ...   one after another on the one GPU; prints only trouble
B=/Applications/Blender.app/Contents/MacOS/Blender; S=$1; W=$2; shift 2; cd "$(dirname "$0")"
for s in "$@"; do "$B" -b --factory-startup -P studio6.py -- "$s" "$PWD/out" "$S" "$W" 2>&1 | grep -E 'Error|error|Traceback|line [0-9]+|missing|^done|cpu' ; done
