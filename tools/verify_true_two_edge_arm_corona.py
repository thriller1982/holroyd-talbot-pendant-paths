"""Exact original-graph checks for rank weights and biased hub marginals.
Does not attempt to verify a universal EKR theorem by finite search."""
from functools import cache
from itertools import combinations
from math import comb
from random import Random
@cache
def C(n,k):return comb(n,k) if n>=k>=0 else 0

def one_sample(rng,h,case):
    original=[rng.randint(1,6) if (i+case)%3 else 1 for i in range(h)]
    p=sum(original)
    if p<2:return [0]*5
    e=[0]*h
    if case%3:
        for z in range(1,h):
            for w in range(z):
                if rng.random() < (0.21 if case%3==1 else 0.55):
                    e[z]|=1<<w;e[w]|=1<<z
    r=p//2 if case%4 else rng.randint(1,p//2)
    start=[0]
    for q in original:start.append(start[-1]+q)
    loc=[z for z,q in enumerate(original) for _ in range(q)]
    out=[0]*5
    for _ in range(8):
        s=rng.randrange(r+1)
        flags=set()
        if _%2:
            for z in rng.sample(range(h),h):
                if len(flags)+original[z]<=s:
                    flags.update(range(start[z],start[z+1]))
                    if _%4==1:break
        flags.update(rng.sample([i for i in range(p) if i not in flags],s-len(flags)))
        width=original[:]
        for i in flags:width[loc[i]]-=1
        K=r-s; N=p-s
        masks=[(0,0,0)]
        for z,q in enumerate(width):
            masks += [(P|1<<z,j+1,n+q) for P,j,n in masks if not (e[z]&P)]
        orig_count=sum(C(N-n,K-j) for P,j,n in masks)
        if p<=9:
            H=[(z,h+i) for i,z in enumerate(loc)]+[(u,v) for u in range(h) for v in range(u) if e[u]&(1<<v)]
            live=[u for u in range(h+p) if u<h or u-h not in flags]
            actual=0
            for L in combinations(live,K):
                A=set(L)
                if all(not (u in A and v in A) for u,v in H):actual+=1
            assert actual==orig_count,(original,e,r,flags,actual,orig_count)
            out[0]+=1
        elif case%5==0:
            middle=sum(C(N-n,K-1-j) for P,j,n in masks)
            assert 6*K*orig_count>=(5*N-6*(K-1))*middle
            out[1]+=1
        if K:
            for z,q in enumerate(width):
                if not q:continue
                larger=sum(C(N-n-(not (P>>z&1)),K-1-j) for P,j,n in masks)
                assert larger<=orig_count,(original,width,e,z,K,larger,orig_count)
                out[2]+=1
        tau=sorted(range(h),key=lambda z:0 if width[z]==0 else 1 if original[z]==width[z]==1 else 2)
        data=[0]*(1<<h)
        for P,j,n in masks:
            perm=sum(1<<i for i,z in enumerate(tau) if P>>z&1)
            data[perm]=C(N-n,K-j)
        for i in range(h-1,-1,-1):
            z=tau[i]; q=width[z]
            num,den=(5,8) if not q else (3,8) if q==original[z] else (1,2)
            size=1<<i
            for P in range(size):
                inc=data[P+size];tot=data[P]+inc
                if tot:
                    assert den*inc<=num*tot,(original,width,e,z,K,inc,tot)
                    out[3]+=1
                    if not q and 2*inc>tot:out[4]+=1
                data[P]=tot
        assert data[0]==orig_count
    return out

def test():
    rng=Random(421325);total=[0]*5
    for h in range(1,12):
        for case in range(100):
            total=[a+b for a,b in zip(total,one_sample(rng,h,case))]
    print("direct real rank counts, auxiliary rank ratios, real one-owner losses, biased conditionals, unfavourable fair-bit controls:",total)
if __name__=='__main__':test()
