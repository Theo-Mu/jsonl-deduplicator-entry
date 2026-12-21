from json import*
from glob import*
n,= glob('/input/*');s = {}
for d in open(n,'rb'):
 try:
  f=loads(d,parse_constant=int)
  if(a:=f['id'])>''and type(b:=f['ts'])==int and b>s.get(a,[b-1])[0]:s[a]=b,a,f
 except:n
open('/output/'+n[7:-2]+'out','w').writelines(dumps(f,separators=',:') + '\n'for b,a,f in sorted(s.values()))