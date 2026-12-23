from geo import *
from figures import *
r='mandab';w='world'
paths=dict(
 n=path(r,[(45.55,12.28),(44.6,12.18),(43.95,12.25),(43.60,12.42),(43.37,12.60),(43.29,12.72),(43.24,12.95),(43.08,13.28),(42.86,13.62),(42.35,14.25),(41.85,14.85)],ships=1,t=36,s=3.3,w=.5),
 s=path(r,[(41.55,14.75),(42.05,14.12),(42.55,13.58),(42.90,13.17),(43.09,12.90),(43.22,12.70),(43.33,12.53),(43.52,12.33),(43.95,12.10),(44.6,12.02),(45.55,12.10)],ships=1,t=36,s=3.3,w=.5),
 suez=path(w,[(62,15),(54,13.2),(46,12.1),(43.3,12.6),(41,16),(37.5,21.5),(34.5,26.8),(32.55,29.8),(32.3,31.6),(25,33.6),(17,35.2),(11.4,37.7),(3,37.6),(-3,36),(-6,35.95),(-9.9,36.8),(-10.3,43.6),(-6,48.6),(0.5,50.4),(3.6,52.2)],land=1,h=1.5,w=1.0,c='#ffb45e',grow=[6,5]),
 cape=path(w,[(62,15),(56,3),(48,-7),(42.5,-14),(39.5,-21),(34,-30),(27,-35),(18,-36),(9,-24),(-3,-6),(-14,4),(-20,15),(-18.5,25),(-13,35),(-11,43.6),(-6.4,48.6),(0.5,50.4),(3.6,52.2)],land=1,h=1.5,w=1.0,c='#57b7ff',grow=[6,9]))
check(paths)
B=(43.47,12.68);K=(43.25,13.81);M=(43.24,13.20);D=(43.42,12.98);S=(43.78,12.69);AD=(44.95,12.76)
C=dict(north=coast(r,(42.95,14.75),K),mocha=coast(r,K,M),dhubab=coast(r,M,B),suq=coast(r,B,S),aden=coast(r,S,AD),mayun=island(r,(43.42,12.655),h=11))
for k,c in C.items():print(k,len(c['p']),round(sum(math.dist(a,b) for a,b in zip(c['p'],c['p'][1:]))),'km')
G=lambda *a:dict(zip(('north','mocha','dhubab','suq','aden','mayun'),a))
C0=G(['h'],['g'],['g'],['g'],['g'],['g']);C1=G(['h'],['h'],['g'],['g'],['g'],['g']);C2=G(['h'],['h'],['h'],['g'],['g'],['h']);C3=G(['h'],['u','?'],['g'],['g'],['g'],['u','?']);C4=G(['h'],['h','?'],['h'],['h','?'],['g'],['h','?'])
def make(L):
    xy=lambda lo,la:dict(zip('xy',P(r,lo,la)));lb=L['labels'];H=L['hud'];q=lambda x,y,d,az,el,h=0,**k:dict(r=r,**dict(zip('xy',P(r,x,y))),d=d,az=az,el=el,h=h,**k)
    f=lambda n:dict(n=(n+1)//2,s=n//2);hd=lambda k,v,dp=0:dict(v=v,t=H[k][0],d=H[k][1],dp=dp);day=lambda i:round(MONTHS[i][1]/MONTHS[i][2]);now=day(-1)
    poses=[q(43.2,12.85,300,-24,28,fl=f(now),ctl=C4,hud=None,key='ctl'),
     q(43.36,12.62,86,-30,30,fl=f(now),ln=dict(n=.4,s=.4),hud=hd('w',29)),
     q(43.2,12.9,270,10,40,seq=[dict(fl=f(day(0)),hud=hd('t0',day(0)),w=4),dict(fl=f(now),hud=hd('t1',now),w=9)]),
     q(43.4,13.15,175,-38,33,fl=f(day(3)),key='ctl',seq=[dict(ctl=C0,hud=dict(v=9,t=H['sep'],d=H['s0'],dp=0),w=2.6),dict(ctl=C1,hud=dict(v=10,t=H['sep'],d=H['s1'],dp=0),w=3.4),dict(ctl=C2,hud=dict(v=11,t=H['sep'],d=H['s2'],dp=0),w=9)]),
     q(43.4,13.15,165,-32,36,fl=f(day(4)),key='ctl',ctl=C3,hud=dict(v=5,t=H['oct'],d=H['o'],dp=0)),
     q(43.6,12.85,150,-20,33,fl=f(now),key='ctl',ctl=C4,hud=dict(v=15,t=H['nov'],d=H['n'],dp=0)),
     dict(r=w,**dict(zip('xy',P(w,30,1))),d=415,az=0,el=62,h=0,ln=dict(suez=1,cape=1),hud=hd('cape',15)),
     q(43.3,12.95,255,-16,38,key='ctl')]
    g=lambda i,c,s,**o:dict(t=lb[i],**xy(*c),s=s,**o)
    labels=[g('ye',(44.2,13.9),[0,2,3,4,5,7],k='geo',up=0),g('dj',(42.75,11.75),[0,1,2,5,7],k='geo',up=0),g('er',(42.0,13.1),[0,2,3,7],k='geo',up=0),g('red',(42.35,14.15),[0,2,7],k='sea',h=.2,up=0),g('goa',(44.6,12.2),[0,2,5,7],k='sea',h=.2,up=0),
     g('mayun',(43.42,12.655),[1,3,4,5,7],up=44,p=3),g('dhubab',(43.42,12.98),[1,3,4,5,7],p=2),g('mocha',(43.24,13.32),[2,3,4,5,7],p=2),g('aden',(45.0,12.8),[0,2,5,7]),g('kh',(43.25,13.81),[3,4],wide=1),
     g('ch1',(43.445,12.685),[1],h=.3,k='hot',up=70,p=1),g('ch2',(43.30,12.52),[1],h=.3,k='hot',up=26,p=4)]
    wx=lambda lo,la:dict(zip('xy',P(w,lo,la)));labels+=[dict(t=lb['ws'],**wx(30.5,33.2),h=1,k='hot',up=26,s=[6],p=3),dict(t=lb['wc'],**wx(17,-36),h=1,k='hot blue',up=26,s=[6],p=3),dict(t=lb['wb'],**wx(43.3,12.6),h=1,up=30,s=[6],p=2),dict(t=lb['wa'],**wx(62,15),h=1,up=24,s=[6],p=1),dict(t=lb['we'],**wx(3.6,52.2),h=1,up=24,s=[6],p=1)]
    CT=[C0,C0,C0,C2,C3,C4];items=[dict(l=l,fl=f(day(i)),ctl=CT[i],b=f'<b class="n">{m[1]:,}</b> {L["permonth"]}<p>{n}</p>') for i,(m,(l,n)) in enumerate(zip(MONTHS,L['months']))]
    return dict(regions=[r,w],paths=paths,coasts=C,poses=poses,labels=labels,x=dict(type='months',items=items,start=len(items)-1))
LINKS=dict(en=dict(hormuz='https://www.aa.com.tr/ar/p/aa-hormuz',ports='https://www.aa.com.tr/ar/p/aa-redsea-ports'),ar=dict(hormuz='https://www.aa.com.tr/ar/p/aa-ar-hormuz',ports='https://www.aa.com.tr/ar/p/aa-ar-redsea-ports'))
