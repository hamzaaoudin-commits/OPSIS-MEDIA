import json,sys
d=json.load(open('/tmp/p7/base.json'))
for k in sys.argv[1:]: print('=====',k); print('\n'.join(d[k]))
