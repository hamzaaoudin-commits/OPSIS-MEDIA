import json
d=json.load(open('/tmp/p7/base.json'));o=json.load(open('/tmp/p7/out.json'))
nb=lambda ps:sum(len(p.split()) for p in ps if p[0] not in '#*@!')
print(sorted([(2300-nb(v),k) for k,v in d.items() if o[k]==v]))
