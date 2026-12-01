import numpy as np, math
from wordfreq import top_n_list, word_frequency
def norm(w):
    w=w.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
    return ''.join(c for c in w if 'a'<=c<='z')
words=top_n_list('de',40000)
T=np.full((26,26,26),0.02)
top=[(norm(w),word_frequency(w,'de')) for w in words]
for n,f in top:
    s=n
    for i in range(len(s)-2): T[ord(s[i])-97,ord(s[i+1])-97,ord(s[i+2])-97]+=f
# glue
for w1,f1 in top[:500]:
    for w2,f2 in top[:500]:
        s=w1[-2:]+w2[:2]
        if len(s)==4:
            for i in range(2): T[ord(s[i])-97,ord(s[i+1])-97,ord(s[i+2])-97]+=f1*f2*60
T=np.log(T/T.sum(2,keepdims=True))
C={'A':'AQOUC','Q':'QAOG','O':'OQA','U':'UAN','R':'RKSB','K':'KR','S':'SRD','I':'IJFT','J':'JIF','F':'FIJTP','T':'TFI','C':'CEL','E':'ECL','L':'LCE','N':'NUMH','D':'DS','G':'GQ','H':'HNK','B':'BR','W':'WMN','P':'PFQ','Z':'ZL','M':'MW','V':'V','X':'X','Y':'Y'}
K=[17,14,12,0]
groups="""BQWT VQWN NYZE CLHE WNSR ROVT DNSR JDUI UGBG REHF UQWS BUUW NUHR PQOR RQ?T N?RO APRN VAFG NZRE APRN ?OSF AA?S NZBO LTAA U?GO ?UST ?Q?D NEOT FGBG ???? ???? JOBD RSPA DQWH NDBE DQBR NPCA CQEB NDVA UNXA NSSR RQFG RZOU BEWC QFUE WAAM NZ""".split()
ct=[]; 
for g in groups:
    for i,ch in enumerate(g): ct.append((ch,i))
PEN=3.0
cands=[]
for ch,i in ct:
    opts={}
    if ch=='?':
        for x in range(26): opts[chr((x+K[i])%26+97)]=(chr(x+65),-1.0)
    else:
        for alt in C.get(ch,ch):
            p=chr((ord(alt)-65+K[i])%26+97); pen=0 if alt==ch else -PEN
            if p not in opts or opts[p][1]<pen: opts[p]=(alt,pen)
    cands.append(opts)
# viterbi over (prev2,prev1)
from collections import defaultdict
beam={('',''):(0.0,[])}
for pos,opts in enumerate(cands):
    nb={}
    for (a,b),(sc,path) in beam.items():
        for p,(alt,pen) in opts.items():
            s=sc+pen+(T[ord(a)-97,ord(b)-97,ord(p)-97] if a else 0)
            key=(b,p)
            if key not in nb or nb[key][0]<s: nb[key]=(s,path+[(p,alt)])
    beam=dict(sorted(nb.items(),key=lambda kv:-kv[1][0])[:400])
best=max(beam.values(),key=lambda v:v[0])
pt=''.join(p for p,a in best[1]); alt=''.join(a for p,a in best[1])
orig=''.join(ch for ch,i in ct)
out=[];o=0
for g in groups:
    n=len(g); out.append((g,alt[o:o+n],pt[o:o+n])); o+=n
for g,a,p in out: print(g,a,p, '' if g==a else '*')
print(pt)
