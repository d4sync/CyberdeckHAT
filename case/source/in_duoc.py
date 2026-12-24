# -*- coding: utf-8 -*-
"""Cat lop nhu phan mem in (dau phun 0.4, lop 0.2): tim cho nho ra khong co gi do, cho mong hon mot duong nhua.
python in_duoc.py file.stl ..."""
import sys,os,numpy as np,trimesh; from shapely.ops import unary_union; from shapely.geometry import Point
LAYER,W=.2,.42
def polys(g): return [] if g.is_empty else [q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon']
for f in sys.argv[1:]:
    m=trimesh.load(f); zs=np.arange(LAYER/2+.013,m.bounds[1][2],LAYER); S=m.section_multiplane([0,0,0],[0,0,1],zs); prev=None; over=[]; thin=[]
    for z,q in zip(zs,S):
        if q is None: continue
        T=np.array(q.metadata['to_3D']) if 'to_3D' in q.metadata else np.eye(4); L=unary_union([p.buffer(0) for p in q.polygons_full])
        import shapely.affinity as A; L=A.affine_transform(L,[T[0,0],T[0,1],T[1,0],T[1,1],T[0,3],T[1,3]])
        if prev is not None:
            for u in polys(L-prev.buffer(LAYER*1.05)):
                if u.area<.25: continue
                d=max(prev.distance(Point(c)) for c in u.exterior.segmentize(.3).coords); over.append((d,u.area,z,u.bounds,u.distance(prev)>LAYER*1.2))
        op=L.buffer(-W/2+.01).buffer(W/2+.02)
        for u in polys(L-op):
            if u.area>.12: thin.append((u.area,z,u.bounds))
        prev=L
    print('%s: %d lop'%(os.path.basename(f),len(zs)))
    done=[]
    for d,a,z,b,isl in sorted(over,reverse=True):
        c=((b[0]+b[2])/2,(b[1]+b[3])/2)
        if d<.7 or any(abs(c[0]-e[0])<3 and abs(c[1]-e[1])<3 and abs(z-e[2])<1.5 for e in done): continue
        done.append((*c,z)); print('   nho ra %.2f mm%s, %.1f mm2, cao %.1f, x %.1f..%.1f y %.1f..%.1f'%(d,' LO LUNG' if isl else '',a,z,b[0],b[2],b[1],b[3]))
        if len(done)==9: break
    ar=sum(t[0] for t in thin)*LAYER; print('   khong du mot duong nhua: %.2f mm3'%ar,[('%.2f mm2'%a,'cao %.1f'%z,[round(c,1) for c in b]) for a,z,b in sorted(thin,reverse=True)[:3]])
