from functools import cache
from random import Random
from itertools import combinations
from math import comb
@cache
def C(n,k):return comb(n,k) if 0<=k<=n else 0
def above_phi(n,d,r):
    t=2*n-d*r
    return t>=0 and t*t>=5*(d*r)**2

def verify():
    rng=Random(121256);profiles=weights=bridge=bits=minfacet=0
    for t in range(660):
        n=rng.randint(1,6)
        A=[0]*n
        for i in range(n):
            for j in range(i):
                if rng.random()<0.38:
                    A[i]|=1<<j; A[j]|=1<<i
        q2=[rng.randrange(0,3) if t%3 else 0 for _ in A]
        q3=[rng.randrange(0,7) if q else rng.randrange(1,7) for q in q2]
        hidden=[i for i,q in enumerate(q2) if q]
        L=[i for i,q in enumerate(q2) if not q]
        H=[('base',i) for i in hidden]+[('arm',i) for i,b in enumerate(q3) for _ in range(b)]
        e=[0]*len(H); owner=[]
        for z,(typ,i) in enumerate(H):
            owner.extend([z]*(q2[i] if typ=='base' else 1))
            for y,(typ2,j) in enumerate(H[:z]):
                if typ==typ2=='base' and A[i]>>j&1 or typ!=typ2 and i==j:
                    e[z]|=1<<y;e[y]|=1<<z
        p=len(owner); eta,d=(1,1) if max(q2)<=1 else (5,6)
        E=sum(1<<i for i in L)
        minimal_visible=min((s.bit_count() for s in range(1<<n) if not s&~E and
                         all(not(A[i]&s) if s>>i&1 else bool(A[i]&s) for i in L)),default=0)
        r=(p+minimal_visible)//2
        while r and not above_phi(eta*p,d,r):r-=1
        if not r:continue
        profiles+=1
        h=len(H); q=[0]*h
        for z in owner:q[z]+=1
        # When small enough, independently enumerate actual whole graph independent domination.
        if not hidden and p<=5:
            V=n+3*p; real=A+[0]*(3*p)
            off=n
            for typ,i in H:
                real[i]|=1<<off;real[off]|=1<<i | 1<<(off+1)
                real[off+1]|=1<<off |1<<(off+2);real[off+2]|=1<<(off+1)
                off+=3
            mm=V+1
            for S in range(1<<V):
                if S.bit_count()>=mm:continue
                if all(not (real[j]&S) if S>>j&1 else bool(real[j]&S) for j in range(V)):
                    mm=S.bit_count()
            assert mm==p+minimal_visible
            minfacet+=1
        def fibre(V,T,k,return_modes=False):
            Q=q.copy()
            for i in T: Q[owner[i]]-=1
            M=[(0,0,0)]
            for z,(typ,i) in enumerate(H):
                if V>>i&1 if typ=='arm' else bool(V&A[i]):
                    continue
                M += [(S|1<<z,j+1,b+Q[z]) for S,j,b in M if not S&e[z]]
            N=p-len(T)
            if return_modes:return Q,{S:C(N-b,k-j) for S,j,b in M}
            return sum(C(N-b,k-j) for S,j,b in M)
        # Avoid exponentially huge probes when all n=6 roots have >=5 arms.
        if h>12:continue
        for _ in range(7):
            V=0
            for i in L:
                if not V&A[i] and rng.random()<0.32 and V.bit_count()<r:V|=1<<i
            T=set(rng.sample(range(p),rng.randrange(r-V.bit_count()+1)))
            K=r-V.bit_count()-len(T)
            Q,modes=fibre(V,T,K,True)
            w=sum(modes.values())
            if K:
                for j in rng.sample([i for i in range(p) if i not in T],min(2,p-len(T))):
                    assert w>=fibre(V,T|{j},K-1),(t,q2,q3,V,T,K,j)
                    weights+=1
                for i in L:
                    if not V>>i&1 and not V&A[i]:
                        assert w>=fibre(V|1<<i,T,K-1),(t,q2,q3,V,T,K,i)
                        bridge+=1
            order=sorted(range(h),key=lambda z:0 if Q[z]==0 else 1 if Q[z]==q[z]==1 else 2)
            R=[0]*(1<<h)
            for S,v in modes.items():
                R[sum(1<<i for i,z in enumerate(order) if S>>z&1)]=v
            for i in range(h-1,-1,-1):
                z=order[i];sz=1<<i
                for S in range(sz):
                    inc=R[S+sz];tot=R[S]+inc
                    if tot:
                        if Q[z]==0:
                            assert (tot+2*inc)**2<=5*tot*tot
                        elif Q[z]==q[z]:
                            assert (3*tot-2*inc)**2>=5*tot*tot
                        else: assert 2*inc<=tot
                        bits+=1
                    R[S]=tot
    print("base/arm profiles",profiles,"leaf weight checks",weights,"real visible bridge weight checks",bridge,"exact golden conditionals",bits,"direct minfacet checks",minfacet)
if __name__=='__main__':verify()
