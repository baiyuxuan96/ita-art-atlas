# curator helper: dated presence-like sentences from an artist's English Wikipedia article
F="born|moved|went |travel|arriv|left |return|settled|lived|resid|stay|visit|apprentic|trained|fled|exile|summon|invited|called|died|was in |journey|spent|worked in|remained|document|recorded|enrolled|guild|appointed|in the service"
for a in "$@"; do echo "### $a (en)"; python grep_source.py $a "\b1[3-8][0-9][0-9]\b" --max-chars ${MC:-210} | grep -iE "$F" | head -${MAXL:-14}; done
