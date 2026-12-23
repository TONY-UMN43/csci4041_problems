import random
# stack = []
# def dfs(x,y,visisted):
#     if ((x,y) not in visisted):
#         stack.append(x,y)



# test_maze = [[0,1,1,1],
#              [1,1,1,1],
#              [1,1,1,1],
#              [1,1,1,1]]

# def remove_wall(x,y,maze):
     

def in_bounds(x,y,n,m):
    if (0 <= x < n and 0 <= y < m):
        return True
    return False

import random

def maze_generator(sizex,sizey):
    Walls=[[[1,1,1,1] for a in range(sizex)] for b in range(sizey)]
    x=0
    y=0
    # visitsum=0
    currentnode=[x,y]
    # visited=[[0 for a in range(sizex)] for b in range(sizey)]
    visited = set()
    visited.add((x,y))
    # visited[x][y]=1
    stack=[[x,y]]
    # n=0
    # while visitsum != (sizex*sizey):#check to see if finished
    while len(stack) > 0:
        options=[0,0,0,0]

        if (in_bounds(x-1,y,sizex,sizey) and (x-1,y) not in visited):
                options[0] = 1
        if (in_bounds(x,y+1,sizex,sizey) and (x,y+1) not in visited):
                options[1] = 1
        if (in_bounds(x+1,y,sizex,sizey) and (x+1,y) not in visited):
                options[2] = 1
        if (in_bounds(x,y-1,sizex,sizey) and (x,y-1) not in visited):
                options[3] = 1
        
        if options==[0,0,0,0]:
            # currentnode=stack[n-1]
            currentnode = stack.pop()
            x=currentnode[0]
            y=currentnode[1]
            # n-=1
            #moves back to previous square/node
        else:
            nodefound=False
            while nodefound==False:
                randomint=random.randint(0,3)
                if options[randomint]==1:
                    if randomint==0:
                        oppisitenode=[currentnode[0]-1,currentnode[1]]
                        Walls[currentnode[0]][currentnode[1]][0]=0
                        Walls[oppisitenode[0]][oppisitenode[1]][2]=0
                    elif randomint==1:
                        oppisitenode=[currentnode[0],currentnode[1]+1]
                        Walls[currentnode[0]][currentnode[1]][1]=0
                        Walls[oppisitenode[0]][oppisitenode[1]][3]=0
                    elif randomint==2:
                        oppisitenode=[currentnode[0]+1,currentnode[1]]
                        Walls[currentnode[0]][currentnode[1]][2]=0
                        Walls[oppisitenode[0]][oppisitenode[1]][0]=0
                    else:
                        oppisitenode=[currentnode[0],currentnode[1]-1]
                        Walls[currentnode[0]][currentnode[1]][3]=0
                        Walls[oppisitenode[0]][oppisitenode[1]][1]=0
                    # n+=1
                    # stack.insert(n,oppisitenode)
                    stack.append(oppisitenode)
                    currentnode=oppisitenode
                    # visited[currentnode[1]][currentnode[0]]=1
                    visited.add((currentnode[0],currentnode[1]))
                    x=currentnode[0]
                    y=currentnode[1]
                    nodefound=True
        # print(len(visited))
        # visitsum=len(visited)
        
    return(Walls)


# print(maze_generator(5,5))



# 1st dimension: which column
# 2nd dimension: which row
# 3rd dimension: which wall
new_maze = maze_generator(20,20)
# print("\033[0;37;94m Normal text\n")x
# print('re')




