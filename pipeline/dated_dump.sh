# curator helper: every sentence with a year, English then Italian article, capped per language
for a in "$@"; do
  it=$(python -c "import json;print((json.load(open('../data/raw/wikidata/artists.json',encoding='utf-8'))['artists']['$a'].get('itwiki') or '').replace(' ','_'))")
  echo "### $a"
  python grep_source.py $a "\b1[3-8][0-9][0-9]\b" --max-chars ${MC:-190} | grep -viE "^- .*(museum|gallery|collection|cm\b|oil on|tempera on|bibliography)" | head -${EN:-8} | sed 's/^/EN /'
  [ -n "$it" ] && python grep_source.py "https://it.wikipedia.org/wiki/$it" "\b1[3-8][0-9][0-9]\b" --max-chars ${MC:-190} 2>/dev/null | grep -v fetched | grep -viE "museo|galleria|collezione|cm\b|olio su|tempera su|bibliografia" | head -${IT:-10} | sed 's/^/IT /'
done
