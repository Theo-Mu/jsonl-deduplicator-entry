
from glob import*
from json import*
b, = glob('/input/*')
rows = {}
for row in open(b,'rb'):
 try:
  n=loads(row,parse_constant=1)
  if (i:=n['id'])>''and type(number:=n['ts'])== int and(i not in rows or number> rows[i][0]): rows[i]=number,i,n
 except:0
open('/output'+b[6:-2]+'out','w').write('\n'.join(dumps(n,separators=',:') for number,i,n in sorted(rows.values())))