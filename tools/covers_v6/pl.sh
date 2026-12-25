# pl.sh sortie modules...
cd /tmp/nv; o=$1; shift; rm -f /tmp/fz/x$o.png
python3 - "$o" "$@" <<'P' 2>&1 | tail -3 | cut -c1-500
import sys,importlib,json;sys.path.insert(0,'/tmp/nv')
import sc0;T={}
for m in sys.argv[2:]:
    sc0.O.clear();importlib.import_module(m);T.update({k:sc0.norm(v) for k,v in sc0.O.items()})
json.dump(T,open(f'/tmp/fz/p{sys.argv[1]}.json','w'),ensure_ascii=False);print(len(T))
P
cd /tmp/fz; NODE_PATH=$(npm root -g) node tsheet.js p$o.json $(python3 -c "import json;print(','.join(json.load(open('p$o.json'))))") x$o.png 300 7 1 >/dev/null; ls x$o.png
