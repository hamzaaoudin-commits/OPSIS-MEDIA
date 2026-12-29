import json,re,sys
CV=json.load(open('data/covers.json'))
def enfants(s):
    a=s.index('>')+1; end=s.rindex('</svg>'); i=a; out=[]
    rx=re.compile(r'<(/?)([\w-]+)([^>]*?)(/?)>')
    while i<end:
        m=rx.search(s,i)
        if not m or m.start()>=end: break
        d=0; j=m.start(); st=j
        while True:
            m=rx.search(s,j); j=m.end()
            if m[1]: d-=1
            elif not m[4]: d+=1
            if d==0: break
        out.append(s[st:j]); i=j
    return s[:a],out
