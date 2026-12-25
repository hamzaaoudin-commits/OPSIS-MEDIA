import json,importlib,sys
import sc0
for m in sys.argv[2:]: importlib.import_module(m)
json.dump({k:norm_(v) if 0 else sc0.norm(v) for k,v in sc0.O.items()},open(sys.argv[1],'w'),ensure_ascii=False);print(len(sc0.O),' '.join(sc0.O))
