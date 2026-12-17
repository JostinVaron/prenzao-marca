set -e
cd /tmp/r34w/h
python3 -I armar.py 80.5 >/dev/null
python3 -I compilar_reg.py /tmp/r34w/reg_glifos.json - - /tmp/r34w/out/t0.otf /tmp/r34w/out/t0.ttf >/dev/null
python3 -I espaciar_reg.py /tmp/r34w/out/t0.otf /tmp/r34w/reg_glifos.json uno /tmp/r34w/m_uno.json >/dev/null
python3 -I compilar_reg.py /tmp/r34w/reg_glifos.json /tmp/r34w/m_uno.json - /tmp/r34w/out/e_uno.otf /tmp/r34w/out/e_uno.ttf >/dev/null
python3 -I kern_reg.py /tmp/r34w/out/e_uno.otf /tmp/r34w/kern.json /tmp/r34w/kern.fea | head -1
python3 -I compilar_reg.py /tmp/r34w/reg_glifos.json /tmp/r34w/m_uno.json /tmp/r34w/kern.fea /tmp/r34w/out/Prenzao-Regular-v3401.otf /tmp/r34w/out/Prenzao-Regular-v3401.ttf
cd /tmp/r34w && python3 -I h/peso3401.py >/dev/null
