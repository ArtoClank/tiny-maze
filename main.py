import os
I,O=[os.getenv(f'MAKEFUN_{x}PUT_DIR',f'/{x.lower()}put')for x in('IN','OUT')]
o='';n=os.listdir(I)[0];p=open(I+'/'+n).read().split()[::-1].pop
for _ in[0]*int(p()):
 r,w=int(p()),int(p())+1;g='#'*w+'#'.join(p()for _ in[0]*r)+'#'*w;j=g.index;v=f={j('S')};e=j('E');d=0
 while f and e not in f:f={q+x for q in f for x in(1,-1,w,-w)if g[q+x]!='#'}-v;v|=f;d+=1
 o+=f'{d*(e in f)or-1}\n'
open(O+'/'+n[:-2]+'out','w').write(o)