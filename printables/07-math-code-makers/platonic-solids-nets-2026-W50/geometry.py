from collections import defaultdict,deque
from math import hypot,sqrt

def neg(v):return tuple(-x for x in v)
def vert(n,u,v,x,y):return tuple(i+x*j+y*k for i,j,k in zip(n,u,v))
def labelled_cube():
    cells={(1,0),(0,1),(1,1),(2,1),(3,1),(1,2)}
    start=(1,1); axes={start:((0,0,1),(1,0,0),(0,1,0))}
    q=deque([start])
    while q:
        a,b=q.popleft();n,u,v=axes[a,b]
        for dx,dy,o in [(1,0,(u,neg(n),v)),(-1,0,(neg(u),n,v)),(0,1,(v,u,neg(n))),(0,-1,(neg(v),u,n))]:
            k=a+dx,b+dy
            if k in cells and k not in axes:axes[k]=o;q.append(k)
    assert len({o[0] for o in axes.values()})==6
    xy=[(0,0),(1,0),(1,1),(0,1)]
    side=31
    # Every key identifies a folded edge; every face has the outward order on paper.
    faces=[([(40+side*(a+x),39+side*(b+y)) for x,y in xy],
            [vert(*axes[a,b],x*2-1,y*2-1) for x,y in xy]) for a,b in sorted(cells)]
    assert len({x for _,v in faces for x in v})==8
    return faces

def labelled_tetra():
    w=53;h=w*sqrt(3)/2;x=105;y=184
    a=(x-w/2,y);b=(x+w/2,y);c=(x,y+h)
    u=(x,y-h);v=(x+w,y+h);w=(x-w,y+h)
    faces=[([a,b,c],[0,1,2]),([a,u,b],[0,3,1]),([b,v,c],[1,3,2]),([c,w,a],[2,3,0])]
    lengths=[hypot(a[0]-b[0],a[1]-b[1]) for p,_ in faces for a,b in zip(p,p[1:]+p[:1])]
    assert max(lengths)-min(lengths)<1e-6
    return faces

def format_point(p):return f'{p[0]:.2f},{p[1]:.2f}'
def key2(a,b):return tuple(sorted((a,b)))
def line(a,b,fold=False):
    return f'<polyline points="{format_point(a)} {format_point(b)}" fill="none" stroke="#222" stroke-width=".38"'+(' stroke-dasharray="1.6 1.1"' if fold else '')+'/>'

def make(faces,sidemark,expected):
    E=defaultdict(list)
    for p,ids in faces:
        for i,a in enumerate(p):
            j=(i+1)%len(p);b=p[j];E[key2(ids[i],ids[j])].append((a,b))
    assert all(len(x)==2 for x in E.values()),E
    F=0;S=0;result=[]
    # Inputs are clockwise on paper, so the right normal points outward.
    for key,edges in sorted(E.items()):
        a,b=edges[0]
        if key2(*edges[1])==key2(a,b):
            F+=1;result.append(line(a,b,True));continue
        S+=1
        for i,(a,b) in enumerate(edges):
            l=hypot(b[0]-a[0],b[1]-a[1]);dx=(b[0]-a[0])/l;dy=(b[1]-a[1])/l
            outward=(dy,-dx);mx=(a[0]+b[0])/2;my=(a[1]+b[1])/2
            if i==0:
                alpha=(a[0]+dx*7+outward[0]*4.8,a[1]+dy*7+outward[1]*4.8)
                beta=(b[0]-dx*7+outward[0]*4.8,b[1]-dy*7+outward[1]*4.8)
                q=' '.join(map(format_point,[a,alpha,beta,b]))
                result.append(f'<polygon points="{q}" fill="#ebebeb"/>')
                result.append(f'<polyline points="{q}" fill="none" stroke="#222" stroke-width=".38"/>')
                result.append(line(a,b,True))
                x=mx+outward[0]*2.5;y=my+outward[1]*2.5
            else:
                result.append(line(a,b))
                x=mx-outward[0]*2.5;y=my-outward[1]*2.5
            result.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" dominant-baseline="central" fill="#222" font-size="2.7">{sidemark}{S}</text>')
    assert (len(E),F,S)==expected,(len(E),F,S)
    return '<svg viewBox="0 0 210 297" aria-hidden="true">'+''.join(result)+'</svg>'

if __name__=='__main__':
    make(labelled_cube(),'C',(12,5,7))
    make(labelled_tetra(),'T',(6,3,3))
    print('cube V8 E12 F6, five in-sheet hinges and seven matched closure seams; tetra V4 E6 F4, three hinges and three matched closure seams')
