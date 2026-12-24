# sh site/checks/pages.sh <out prefix> <wait ms> page...   every scene after the first of each page, eight to a row
O=$1; W=$2; shift 2; cd "$(dirname "$0")/../.."; A=""
for p in "$@"; do n=$(grep -o '<section[^>]*class="sc' public/site/$p.html | wc -l | tr -d ' '); for i in $(seq 1 7); do A="$A $p|$((i<n?i:n))|$W"; done; done
node site/checks/shots.mjs $O 1440 820 7 440 $A
