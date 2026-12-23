"""Coastlines (GSHHG), depth zones, borders and cities (Natural Earth) -> out/<region>.json + <region>_sea.png. Flat land: no relief is drawn because none was measured here."""
import numpy as np,json,math,cv2,sys
from shapely.geometry import Polygon,box,shape,MultiPolygon,LineString
from shapely.ops import unary_union
from shapely.strtree import STRtree
G='/tmp/bm/%s/mpl_toolkits/basemap_data/gshhs%s_%s.dat';NE='/tmp/ne/%s.geojson'
# name: lon0,lon1,lat0,lat1, km per unit, resolution, simplify km, min island km2
REG=dict(hormuz=(54.0,58.9,24.2,28.4,1,'f',.12,.15),mandab=(41.0,45.6,11.0,14.9,1,'f',.12,.15),redsea=(31.0,46.8,11.2,30.6,5,'h',.9,12),world=(-26,112,-41,61,40,'l',9,2500))
def load(res,bb,mn):
    d='h' if res in 'fh' else 'l';raw=np.fromfile(G%(d,'',res),'<f4');out=[]
    b=box(*bb)
    for l in open(G%(d,'meta',res)):
        p=l.split();ty,area,n,s,no,off,cnt=int(p[0]),float(p[1]),int(p[2]),float(p[3]),float(p[4]),int(p[5]),int(p[6])
        if ty!=1 or area<mn or no<bb[1] or s>bb[3]:continue
        a=raw[off//4:(off+cnt)//4].reshape(-1,2).astype(float)
        for sh in(0,-360):
            q=a.copy();q[:,0]+=sh
            if q[:,0].max()<bb[0] or q[:,0].min()>bb[2]:continue
            g=Polygon(q)
            if not g.is_valid:g=g.buffer(0)
            g=g.intersection(b)
            if not g.is_empty:out.append(g)
    return unary_union(out)
def feats(n):return json.load(open(NE%n))['features']
polys=lambda g:[g] if g.geom_type=='Polygon' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='Polygon']
for name in(sys.argv[1:] or REG):
    a0,a1,b0,b1,k,res,simp,mn=REG[name];clo=.45 if k==1 else .9 if k==5 else 0;lc,ac=(a0+a1)/2,(b0+b1)/2;KX=111.32*math.cos(math.radians(ac))/k;KY=110.57/k
    X=lambda lo,la:((lo-lc)*KX,(la-ac)*KY);land=load(res,(a0,b0,a1,b1),mn)
    from shapely.affinity import affine_transform as at
    T=lambda g:at(g,[KX,0,0,KY,-lc*KX,-ac*KY]);L=T(land).buffer(clo/k).buffer(-clo/k).simplify(simp/k);W,H=(a1-a0)*KX,(b1-b0)*KY
    ps=[p for p in polys(L) if p.area>mn/k/k*.6];rings=[[[round(v,3) for v in c] for c in p.exterior.coords[:-1]] for p in ps];holes=[[[[round(v,3) for v in c] for c in r.coords[:-1]] for r in p.interiors] for p in ps]
    # sea texture: R = signed distance to coast, G = depth zone, B unused
    TW=2048 if W>=H else int(2048*W/H);TH=int(TW*H/W);TH-=TH%4;s=TW/W;px=lambda r:np.round((np.array(r)-[-W/2,H/2])*[s,-s]*16).astype(np.int32)
    m=np.zeros((TH,TW),np.uint8)
    for p in polys(L if k<40 else T(land)):
        cv2.fillPoly(m,[px(p.exterior.coords)],255,cv2.LINE_8,4)
        for r in p.interiors:cv2.fillPoly(m,[px(r.coords)],0,cv2.LINE_8,4)
    di=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(255-m,cv2.DIST_L2,5)
    R=np.clip(128+di/s*(127/40),0,255) # +-40 units
    dz=np.zeros((TH,TW),np.float32);bb=box(a0-1,b0-1,a1+1,b1+1)
    for v,f in((60,'K_200'),(110,'J_1000'),(160,'I_2000'),(205,'H_3000'),(250,'G_4000')):
        t=np.zeros((TH,TW),np.uint8)
        for ft in feats('ne_10m_bathymetry_'+f):
            g=shape(ft['geometry'])
            if not g.intersects(bb):continue
            if not g.is_valid:g=g.buffer(0)
            for p in polys(T(g.intersection(bb))):
                cv2.fillPoly(t,[px(p.exterior.coords)],1,cv2.LINE_8,4)
                for r in p.interiors:cv2.fillPoly(t,[px(r.coords)],0,cv2.LINE_8,4)
        dz[t>0]=v
    dz=cv2.GaussianBlur(dz,(0,0),TW/300)
    cv2.imwrite(f'out/{name}_sea.png',cv2.resize(np.dstack([np.zeros_like(R),dz,R]).astype(np.uint8),(TW//2,TH//2),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_PNG_COMPRESSION,9])
    bd=[]
    for ft in feats('ne_10m_admin_0_boundary_lines_land'):
        g=shape(ft['geometry']).intersection(box(a0,b0,a1,b1))
        for l in([g] if g.geom_type=='LineString' else getattr(g,'geoms',[])):
            if l.length>.02:bd.append([[round(v,2) for v in X(*c[:2])] for c in l.simplify(.005*k**.8).coords])
    ct=[]
    for ft in feats('ne_10m_populated_places'):
        p=ft['properties'];lo,la=ft['geometry']['coordinates'][:2]
        if a0<lo<a1 and b0<la<b1:
            pop=max(p.get('POP_MAX') or 0,p.get('POP_MIN') or 0)
            if name!='world' or pop>400000:ct.append([*[round(v,2) for v in X(lo,la)],round(pop/1000)])
    json.dump(dict(w=round(W,2),h=round(H,2),lc=lc,ac=ac,kx=KX,ky=KY,k=k,rings=rings,holes=holes,bd=bd,ct=ct),open(f'out/{name}.json','w'),separators=(',',':'))
    print(name,round(W),round(H),'rings',len(rings),'pts',sum(map(len,rings)),'cities',len(ct),TW,TH)
