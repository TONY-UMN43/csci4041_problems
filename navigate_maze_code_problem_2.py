from create_maze_code_problem_1 import maze_generator, in_bounds


def bfs_maze(maze):
    # [west,south,east,north]
    queue = []
    visited = set()
    # visited_tracker = []
    visit_track = {(0,0):""}
    queue.append((0,0))
    # visited.add((0,0))
    short_path = []
    while (len(queue) > 0):
        cords = queue.pop(0)
        # print((len(maze)),len(maze[0]))
        # for wall in range(3):
        # i = 0
        if (cords[0]==len(maze)-1) and cords[1] == len(maze[0])-1:
            short_path.append(cords)
            i = visit_track[cords]
            while (i != ""):
                short_path.insert(0,i)
                i = visit_track[i]
            return short_path

        # if (in_bounds(cords[0]-1,cords[1],len(maze),len(maze[0])) and maze[cords[0]][cords[1]][0] == 0 and (cords[0]-1,cords[1]) not in visited):
        if (in_bounds(cords[0]-1,cords[1],len(maze),len(maze[0])) and maze[cords[0]][cords[1]][0] == 0 and (cords[0]-1,cords[1]) not in visit_track):

                # if (in_bounds(cords[0]-1,cords[1],len(maze),len(maze[0]))):
                    queue.append((cords[0]-1,cords[1]))
                    # visited.add((cords[0]-1,cords[1]))
                    visit_track[(cords[0]-1,cords[1])] = (cords[0],cords[1])
                    
        if (in_bounds(cords[0],cords[1]+1,len(maze),len(maze[0])) and maze[cords[0]][cords[1]][1] == 0 and (cords[0],cords[1]+1) not in visit_track):
                # if (in_bounds(cords[0],cords[1]+1,len(maze),len(maze[0]))):
                    queue.append((cords[0],cords[1]+1))
                    # visited.add((cords[0],cords[1]+1))
                    # visited_tracker.append(((cords[0],cords[1]+1),(cords[0],cords[1])))
                    visit_track[(cords[0],cords[1]+1)] = (cords[0],cords[1])
        if (in_bounds(cords[0]+1,cords[1],len(maze),len(maze[0])) and maze[cords[0]][cords[1]][2] == 0 and (cords[0]+1,cords[1]) not in visit_track):
                # if (in_bounds(cords[0]+1,cords[1],len(maze),len(maze[0]))):
                    queue.append((cords[0]+1,cords[1]))
                    # visited.add((cords[0]+1,cords[1]))
                    # visited_tracker.append(((cords[0]+1,cords[1]),(cords[0],cords[1])))
                    visit_track[(cords[0]+1,cords[1])] = (cords[0],cords[1])

                # maze[cords[0]+1][cords[1]][wall] = "\033[32m" +"3" + "\033[0m"
        if (in_bounds(cords[0],cords[1]-1,len(maze),len(maze[0])) and maze[cords[0]][cords[1]][3] == 0 and (cords[0],cords[1]-1) not in visit_track):
                    queue.append((cords[0],cords[1]-1))
                    # visited.add((cords[0],cords[1]-1))
                    # visited_tracker.append(((cords[0],cords[1]-1),(cords[0],cords[1])))
                    visit_track[(cords[0],cords[1]-1)] = (cords[0],cords[1])

                # maze[cords[0]][cords[1]-1][wall] = "\033[32m" +"3" + "\033[0m"
    # print(visited)
    return False

def printed_maze(visited_list,maze):
    line = ""
    for x in range(len(maze)):
        for y in range(len(maze[0])):
            if ((x,y) in visited_list):
                    #   print(maze[x][y][z])
                    # line += (f"\033[32m{str(maze[x][y])}\033[0m")
                    line += (f"\033[33m1\033[0m")

            else:
                    # print(maze[x][y][z])
                # line += str(maze[x][y])
                line += "-"
        line += "\n"
    print(line)


new_maze = maze_generator(15)
bfs_path = (bfs_maze(new_maze))
printed_maze(bfs_path,new_maze)