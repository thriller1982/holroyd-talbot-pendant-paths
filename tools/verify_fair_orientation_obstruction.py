"""The literal critical-rank calculation in Section 7."""
from math import comb

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            out[i+j]+=u*v
    return out

P=[1,5,6,4,1]               # (1+x)^4+x
F=[1,1]                    # owner's true extra isolated label
for _ in range(44):
    F=mul(F,P)
no=F[88]+comb(176,87)
yes=F[87]
assert no==162817127542957005748575715029837466460495581453801876
assert yes==163058313653176645543921837360014637242128364712949488
assert yes>no
print("p=178, r=89: the exhausted hub bit has exact probability > 1/2.")
