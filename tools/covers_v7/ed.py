import re,json,sys
sys.path.insert(0,'/tmp/nv')
def split(s):
    t=re.findall(r'<[^>]*>|[^<]+',s);head=t[0];o=[];d=0;c=''
    for x in t[1:-1]:
        c+=x
        if x.startswith('</'):d-=1
        elif x.startswith('<') and not x.endswith('/>'):d+=1
        if d==0:o.append(c);c=''
    return head,o
def ed(s,rm=(),mv=(),ins=(),end=''):
    h,o=split(s);rm=set(sum([list(range(*r)) if isinstance(r,tuple) else [r] for r in rm],[]))
    for a,b,sc,cx,cy,dx,dy in mv:
        o[a]=f'<g transform="translate({cx+dx-cx*sc:.2f} {cy+dy-cy*sc:.2f}) scale({sc})">'+o[a];o[b]+='</g>'
    pos={}
    for i,x in ins: pos.setdefault(i,'');pos[i]+=x
    return h+''.join(pos.get(i,'')+('' if i in rm else x) for i,x in enumerate(o))+pos.get(len(o),'')+end+'</svg>'
