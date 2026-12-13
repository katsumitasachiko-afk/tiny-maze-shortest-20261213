import glob,re
p,=glob.glob('/input/*')
o=open('/output/'+p[7:-2]+'out','w')
for g in re.split(r'\d.*\n',open(p).read())[2:]:
 c,s,e=map(g.find,'\nSE');c+=1;a={i for i,x in enumerate(g)if x in'.SE'};d=0;q={s}
 while q and{e}-q:
  a-=q;q={i+j for i in q for j in(c,-c,-1,1)}&a;d+=1
 print(q and d or -1,file=o)
