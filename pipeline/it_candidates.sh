# curator helper: dated candidate sentences from an artist's Italian Wikipedia article
F="nato|nacque|trasfer|soggiorn|si rec|tornò|ritorn|document|risiede|abitò|morì|attivo a|lavorò|presente|chiamato|giunse|arriv|lasci|partì|si stabil|a Firenze|a Siena|ad Assisi|a Napoli|ad Avignone|a Pisa|a Roma|a Cortona|ad Arezzo|a Padova|a Verona|a Milano|a Bologna|a Treviso|a Venezia|a Orvieto|a Modena|a Parma|a Lucca|a Pistoia|a Genova|a Rimini|a Prato"
for a in "$@"; do
  t=$(python -c "import json,sys;print(json.load(open('../data/raw/wikidata/artists.json',encoding='utf-8'))['artists']['$a']['itwiki'].replace(' ','_'))")
  echo "### $a  (it:$t)"
  python grep_source.py "https://it.wikipedia.org/wiki/$t" "\b1[0-3][0-9][0-9]\b" --max-chars 220 | grep -iE "$F" | head -${MAXL:-14}
done
