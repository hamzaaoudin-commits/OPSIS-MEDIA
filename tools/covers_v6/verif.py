import ast,sys
# teste chaque cov() séparément
for f in sys.argv[1:]:
    b=open(f+'.py').read().split('\n')
    cur=[];
    for i,l in enumerate(b+['cov(']):
        if l and not l[0].isspace() and cur:
            s='\n'.join(cur)
            try: ast.parse(s)
            except SyntaxError as e:
                L=s.split('\n')[e.lineno-1];print(f,cur[0][:14],e.msg,'...',L[max(0,e.offset-120):e.offset+10])
            cur=[]
        cur.append(l)
