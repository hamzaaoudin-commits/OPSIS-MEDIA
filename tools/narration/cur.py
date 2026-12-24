import json,sys
N=json.load(open('/tmp/tx/out.json'));O=json.load(open('/tmp/tx/orig.json'))
for i in sys.argv[1:]:
    print('\n######',i,O[i]['t']);print('\n'.join(N[i]))
