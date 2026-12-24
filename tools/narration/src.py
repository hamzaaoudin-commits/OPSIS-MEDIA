import json,sys
O=json.load(open('orig.json'));N=json.load(open('out.json'))
for i in sys.argv[1:]:
    print('\n\n######',i,O[i]['t']);print('\n'.join(O[i]['b']));print('--- ACTUEL');print('\n'.join(N[i]))
