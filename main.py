import os,bisect
s=map(int,open(os.getenv('MAKEFUN_INPUT_DIR')+'/'+os.listdir(os.getenv('MAKEFUN_INPUT_DIR'))[0]).read().split());w=open(os.getenv('MAKEFUN_OUTPUT_DIR')+'/'+os.listdir(os.getenv('MAKEFUN_INPUT_DIR'))[0][:-2]+'out','w')
for _ in range(next(s)):
 d=[]
 for _ in range(next(s)):j=bisect.bisect_left(d,x:=next(s));d[j:j+1]=x,
 print(len(d),file=w)