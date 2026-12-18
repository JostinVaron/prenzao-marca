set -e
cd /tmp/r46
for w in "Bold 10 cb" "Regular 7 cr"; do set -- $w
python3 -I condensar.py /tmp/r45/v5/Prenzao-$1.otf $3.otf $2 > info_$1.json
python3 -I nombrar.py $3.otf out/PrenzaoCondensed-$1.otf $1
if [ $1 = Regular ]; then python3 -I zfix2.py out/PrenzaoCondensed-Regular.otf out/PrenzaoCondensed-Regular.otf z 10 40 425; python3 -I zfix2.py out/PrenzaoCondensed-Regular.otf out/PrenzaoCondensed-Regular.otf Z 22 165 550; fi
(cd out && python3 -I ../a_ttf.py PrenzaoCondensed-$1.otf /tmp/r45/v5/Prenzao-$1.ttf PrenzaoCondensed-$1.ttf && python3 -I -c "
from fontTools.ttLib import TTFont; f=TTFont('PrenzaoCondensed-$1.otf'); f.flavor='woff2'; f.save('PrenzaoCondensed-$1.woff2')")
done
cd /tmp; for x in /tmp/r46/out/*; do python3 -I -m ots "$x" >/dev/null 2>&1 || echo "OTS FALLA $x"; done; python3 -I /tmp/r34w/h/orient_check.py /tmp/r46/out/*.otf /tmp/r46/out/*.ttf
