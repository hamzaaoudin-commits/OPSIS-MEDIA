import json,glob,re
cmd=None
KEY="Il change la fin. Il fait mourir"
def walk(o):
  global cmd
  if isinstance(o,dict):
    for v in o.values(): walk(v)
  elif isinstance(o,list):
    for v in o: walk(v)
  elif isinstance(o,str) and KEY in o and "e05.txt" in o and len(o)>5000: cmd=o
fs=glob.glob('/root/.claude/projects/**/*.jsonl',recursive=True)
for f in fs:
  for l in open(f,errors='ignore'):
    if KEY in l: walk(json.loads(l)); print(f,len(l))
print(cmd and len(cmd))
if cmd:
  a=cmd.index("+\"\"\"~~~ C'est l")+4; e="On organise une tournée autour du monde."; b=cmd.index(e,a)+len(e)
  t=open('e05.txt').read(); i=t.index(">>> Seydoux achète les droits")
  open('e05.txt','w').write(t[:i]+cmd[a:b]+"\n")
