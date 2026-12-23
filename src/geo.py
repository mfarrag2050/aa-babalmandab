"""lon/lat -> map units, coast pieces and a check that sea routes stay at sea."""
import json,math,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'map');_c={}
def reg(r):
    if r not in _c:_c[r]=json.load(open(f'{D}/{r}.json'))
    return _c[r]
def P(r,lo,la):d=reg(r);return[round((lo-d['lc'])*d['kx'],2),round((la-d['ac'])*d['ky'],2)]
def path(r,pts,**k):return dict(r=r,p=[P(r,*q) for q in pts],**k)
def inside(ring,x,y):
    c=False
    for (a,b),(e,f) in zip(ring,ring[1:]+ring[:1]):
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a:c=not c
    return c
def dry(r,p):
    d=reg(r);return any(inside(g,*p) and not any(inside(h,*p) for h in d['holes'][i]) for i,g in enumerate(d['rings']))
def check(paths):
    for n,p in paths.items():
        if p.get('land'):continue
        bad=[]
        for a,b in zip(p['p'],p['p'][1:]):
            for i in range(12):
                q=[a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12]
                if dry(p['r'],q):bad.append([round(v,1) for v in q])
        if bad:print('ROUTE ON LAND',n,bad[:6],len(bad))
def coast(r,a,b,**k):
    """shorter piece of the ring between the coast points nearest to a and b"""
    d=reg(r);A,B=P(r,*a),P(r,*b);best=min(((math.dist(q,A),i,j) for i,g in enumerate(d['rings']) if len(g)>200 or k.get('any') for j,q in enumerate(g)));i,j=best[1:];g=d['rings'][i];l=min(range(len(g)),key=lambda z:math.dist(g[z],B));s=lambda x,y:[g[(x+t)%len(g)] for t in range((y-x)%len(g)+1)];ln=lambda q:sum(math.dist(m,n) for m,n in zip(q,q[1:]))
    u,v=s(j,l),s(l,j)[::-1];k.pop('any',0);return dict(r=r,p=u if ln(u)<ln(v) else v,**k)
def island(r,a,**k):
    d=reg(r);A=P(r,*a);g=min((g for g in d['rings'] if len(g)<400),key=lambda g:min(math.dist(q,A) for q in g));return dict(r=r,p=g+[g[0]],**k)
