import json
import math

def read_input(filename):
    with open(filename,"r") as file:
        data=json.load(file)
    return data

def hex_vertices(cx,cy,a):
    corner_points=[]
    for i in range(6):
        x=cx+a*math.cos(math.radians(60*i))
        y=cy+a*math.sin(math.radians(60*i))
        corner_points.append((x,y))
    return corner_points

def is_present_hex(px,py,cx,cy,a):
    dx=abs(cx-px)
    dy=abs(cy-py)
    if dx>a or dy>(math.sqrt(3)/2.0)*a:
        return False
    if math.sqrt(3)*dx+dy<=math.sqrt(3)*a:
        return True
    else:
        return False

def segments_intersect(p1,p2,q1,q2):
    def orientation(a,b,c):
        val=(b[1]-a[1])*(c[0]-b[0])-(b[0]-a[0])*(c[1]-b[1])
        if(abs(val)<1e-12):
            return 0
        if val>0:
            return 1
        else:
            return 2
    o1=orientation(p1,p2,q1)
    o2=orientation(p1,p2,q2)
    o3=orientation(q1,q2,p1)
    o4=orientation(q1,q2,p2)
    if(o1!=o2 and o3!=o4):
        return True
    else:
        return False

def hex_intersects_rect(cx,cy,a,rect):
    rx,ry,rw,rh=rect
    r_left,r_right=rx,rx+rw
    r_bottom,r_top=ry,ry+rh
    half_h=(math.sqrt(3)/2.0)*a
    if(cx+a<r_left or cx-a>r_right or cy+half_h<r_bottom or cy-half_h>r_top):
        return False
    hex_verts=hex_vertices(cx,cy,a)

    #print(hex_verts)
    for vx,vy in hex_verts:
        if(r_left<=vx<=r_right and r_bottom<=vy<=r_top):
            return True

    rect_verts=[(r_left,r_bottom),(r_right,r_bottom),(r_right,r_top),(r_left,r_top),]

    for vx,vy in rect_verts:
        if is_present_hex(vx,vy,cx,cy,a):
            return True

    #print(rect_verts)
    for i in range(6):
        h1=hex_verts[i]
        h2=hex_verts[(i+1)%6]
        for j in range(4):
            r1=rect_verts[j]
            r2=rect_verts[(j+1)%4]
            if segments_intersect(h1,h2,r1,r2):
                return True
    return False

def solve(a,care_areas):
    if not care_areas:
        return []
    dx=1.5*a
    dy=math.sqrt(3)*a
    half_h=dy/2.0
    x0=care_areas[0][0]
    y0=care_areas[0][1]
    visited=set()
    shots=[]
    for rect in care_areas:
        rx,ry,rw,rh=rect
        min_col=math.floor((rx-a-x0)/dx)
        max_col=math.ceil((rx+rw+a-x0)/dx)
        for col in range(min_col,max_col):
            cx=x0+col*dx
            if(col%2!=0):
                y_offset=half_h
            else:
                y_offset=0.0
            min_row=math.floor((ry-half_h-y0-y_offset)/dy)
            max_row=math.ceil((ry+rh+half_h-y0-y_offset)/dy)
            for row in range(min_row,max_row+1):
                if (col,row) in visited:
                    continue
                
                cy=y0+row*dy+y_offset
                if(hex_intersects_rect(cx,cy,a,rect)):
                    visited.add((col,row))
                    shots.append([round(cx,6),round(cy,6)])
    return shots

if __name__=="__main__":
    test_cases=read_input("inputs/Milestone1_input (1).json")
    all_outputs=[]
    for case in test_cases:
        a=case["side"]
        care_areas=case["care_areas"]
        shots=solve(a,care_areas)
        all_outputs.append(shots)
    with open("outputs/milestone1_output.json","w") as out_file:
        json.dump(all_outputs,out_file,indent=2)

