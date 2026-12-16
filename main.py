from json import loads,dumps
from os import environ as e,listdir
i=e.get('MAKEFUN_INPUT_DIR','/input');o=e.get('MAKEFUN_OUTPUT_DIR','/output');n=listdir(i)[0];d={}
for s in open(i+'/'+n,'rb'):
 try:
  r=loads(s.decode(),parse_constant=int);a=r['id'];t=r['ts']
  if type(a)is str and a and type(t)is int and(a not in d or t>d[a][0]):d[a]=t,a,r
 except:pass
w=open(o+'/'+n[:-2]+'out','w').write
for t,a,r in sorted(d.values()):w(dumps(r,separators=(',',':'))+'\n')
