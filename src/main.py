import json

def read_input(filename):
    with open(filename,"r") as file:
        data=json.load(file)
    return data

data = read_input("inputs/Milestone1_input (1).json")
print(data)

def hex_vertices(cx,cy,a):
    corner_points=[]
    for i in range(6):
        x=cx+a*math.cos(math.radians(60*i))
        y=cy+a*math.sin(math.radians(60*i))
        corner_points.append((x,y))
    return corner_points

def is_present_hex(x,y,cx,cy,a):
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
    
    hex_verts=get_hex_vertices(cx,cy,a)
    for vx,vy in hex_verts:
        if(r_left <= vx <=r_right and r_bottom <=vy<=t_top):
            return True
    
    rect_verts=[(r_left,r_bottom),(r_right,r_bottom),(r_right,r_top),(r_left,r_top),]
    for vx,vy in rect_verts:
        if point_in_hex(vx,vy,cx,cy,a):
            return True
    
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

        min_x=min(r[0] for r in care_areas)
        min_y=min(r[1] for r in care_areas)
        max_x=max(r[0]+r[2] for r in care_areas)
        max_y=max(r[1]+r[3] for r in care_areas)

        dx=1.5*a
        dy=math.sqrt(3)*a

        x0=min_x
        y0=min_y

        num_cols=int(math.ceil((max_x-x0)/dx))+2
        num_rows=int(math.ceil((max_y-y0)/dy))+2

        shots=[]

        for col in range(-1,num_cols):
            cx=x0+col*dx
            if(col%2!=0):
                y_offset=dy/2.0
            else:
                y_offset=0.0

        for row in range(-1,num_rows):
            cy=y0+row*dy+y_offset
            if(any(hex_intersects_rect(cx,cy,a,rect) for rect in care_areas)):
                shots.append([round(cx,6),round(cy,6)])
    return shots

if __name__=="__main__":
    data=read_input("inputs/Milestone1_input (1).json")
    a=data[0]
    care_areas=data[1]
    shots=solve(side,care_areas)
    with open("outputs/milestone1_output.json","w") as out_file:
        json.dump(shots,out_file,indent=2)

 

