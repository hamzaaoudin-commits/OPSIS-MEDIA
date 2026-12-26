def run(p,pairs):
    t=open(p).read()
    for after,add in pairs:
        assert after in t,(p,after[:40])
        t=t.replace(after,after+'\n\n'+add,1)
    open(p,'w').write(t)
def count(p):
    t=open(p).read();print(p,len(' '.join(l for l in t.split('\n') if not l.startswith('#')).split()))
