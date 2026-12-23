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

# def maze_generation(maze):
#     stack.append((0,0))
#     visited = set()
#     visited.add((0,0))
#     while len(stack) > 0:
#         curr_cell = stack.pop()
#         if (len(stack) > 0):
#             # selected_neighbor = random.randrange(0,len(stack)-1)
#             # maze[stack[selected_neighbor][0],stack[selected_neighbor][1]] = 0
#             maze[curr_cell[0]][curr_cell[1]] = 0
#         # print(maze)
#         if (in_bounds(curr_cell[0]+1,curr_cell[1],maze) and (curr_cell[0]+1,curr_cell[1]) not in visited):
#             stack.append((curr_cell[0]+1,curr_cell[1]))
#             visited.add((curr_cell[0]+1,curr_cell[1]))
#         if (in_bounds(curr_cell[0]-1,curr_cell[1],maze) and (curr_cell[0]-1,curr_cell[1]) not in visited):
#             stack.append((curr_cell[0]-1,curr_cell[1]))
#             visited.add((curr_cell[0]-1,curr_cell[1]))
#         if (in_bounds(curr_cell[0],curr_cell[1]+1,maze) and (curr_cell[0],curr_cell[1]+1) not in visited):
#             stack.append((curr_cell[0],curr_cell[1]+1))
#             visited.add((curr_cell[0],curr_cell[1]+1))
#         if (in_bounds(curr_cell[0],curr_cell[1]-1,maze) and (curr_cell[0]+1,curr_cell[1]-1) not in visited):
#             stack.append((curr_cell[0],curr_cell[1]-1))
#             visited.add((curr_cell[0],curr_cell[1]-1))
#         # if (maze[curr_cell[0]],maze[curr_cell[1]] == 1):
#         #     selected_neighbor = random.randrange(0,len(stack)-1)
#         #     maze[stack[selected_neighbor][0],stack[selected_neighbor][1]] = 0
#         print(maze)


# print(maze_generation(test_maze))

import random

def maze_generator(sizex,sizey):
    Walls=[[[1,1,1,1] for a in range(sizex)] for b in range(sizey)]
    # Walls[0][0][0] = "0"
    x=0
    y=0
    visitsum=0
    currentnode=[x,y]
    # visited=[[0 for a in range(sizex)] for b in range(sizey)]
    visited = set()
    visited.add((x,y))
    # visited[x][y]=1
    visitn=[[x,y]]
    n=0
    while visitsum != (sizex*sizey):#check to see if finished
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
            # print(len(visited))
            # print(visitn)
            # print(visitn)
            currentnode=visitn[n-1]
            x=currentnode[0]
            y=currentnode[1]
            n-=1
            #moves back to previous square/node
        else:
            nodefound=False
            while nodefound==False:
                randomint=random.randint(0,3)
                if options[randomint]==1:
                    if randomint==0:
                        oppisitenode=[currentnode[0]-1,currentnode[1]]#moves into cell on the left
                        Walls[currentnode[0]][currentnode[1]][0]=0#removing wall left
                        Walls[oppisitenode[0]][oppisitenode[1]][2]=0
                    elif randomint==1:
                        oppisitenode=[currentnode[0],currentnode[1]+1]#moves into cell above
                        Walls[currentnode[0]][currentnode[1]][1]=0#removing wall above
                        Walls[oppisitenode[0]][oppisitenode[1]][3]=0
                    elif randomint==2:
                        oppisitenode=[currentnode[0]+1,currentnode[1]]#moves into cell on the right
                        Walls[currentnode[0]][currentnode[1]][2]=0#removing wall right
                        Walls[oppisitenode[0]][oppisitenode[1]][0]=0
                    else:
                        oppisitenode=[currentnode[0],currentnode[1]-1]#moves into cell below
                        Walls[currentnode[0]][currentnode[1]][3]=0#removing wall below
                        Walls[oppisitenode[0]][oppisitenode[1]][1]=0
                    n+=1
                    visitn.insert(n,oppisitenode)
                    currentnode=oppisitenode
                    # visited[currentnode[1]][currentnode[0]]=1
                    visited.add((currentnode[0],currentnode[1]))
                    x=currentnode[0]
                    y=currentnode[1]
                    nodefound=True
        # print(len(visited))
        visitsum=len(visited)
        
    return(Walls)


# print(maze_generator(5,5))



# 1st dimension: which column
# 2nd dimension: which row
# 3rd dimension: which wall
new_maze = maze_generator(20,20)
# print("\033[0;37;94m Normal text\n")x
# print('re')




