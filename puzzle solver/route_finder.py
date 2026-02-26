###this function  is to find the cost of movement and to prevent errors if we are in-
### the boundaries of the code. a,b,c,d turns to zero if their rescpective coordinate is out of index
def costfunc(list_main,cost1,cost2,cost3,x, y):
    rows_count = len(list_main)
    column_count = len(list_main[0])
    costa = 0
    if x == 0:a = 0
    else:a = 1
    if y == 0:b = 0
    else:b = 1
    if x == column_count - 1:c = 0
    else:c = 1
    if y == rows_count - 1:d = 0
    else:d = 1
    if "0" in [list_main[y - b][x], list_main[y + d][x], list_main[y][x - a], list_main[y][x + c]]:
        costa += cost3
    elif "0" in [list_main[y - b][x - a], list_main[y - b][x + c], list_main[y + d][x - a], list_main[y + d][x + c]]:
        costa += cost2
    else:
        costa += cost1
    return costa


###this is the part of my function where all the recursion happens
def pathfinder(list_main,cost1, cost2, cost3,best_cost,list_to_remember, x=0, y=0,real_cost=0):
    rows_count = len(list_main)
    column_count = len(list_main[0])
    ### check whether the first number in the leftmost part is zero
    if list_main[y][x] =="0":
        return best_cost,list_to_remember
    ###cost of the current position
    real_cost += costfunc(list_main,cost1, cost2, cost3,x, y)
    ### optimization so when the cost of current path exceed the best_cost ,code will terminates itself
    if real_cost >= best_cost and best_cost!=0:
        return best_cost,list_to_remember
    ###marks the current cell
    list_main[y][x] = "X"
    ###when another path is found with lesser cost best_cost gets updated  and current path gets saved
    if x == column_count - 1:
        best_cost=real_cost
        list_to_remember = [r[:] for r in list_main]

    directions = ["right","up","down","left"]
    ####checks for whether destination is out of boundary before going there
    for path in directions:
        if x != column_count - 1 and (list_main[y][x + 1]) not in ["0", "X"] and path =="right":
            best_cost,list_to_remember=pathfinder(list_main, cost1, cost2, cost3,best_cost,list_to_remember ,x + 1, y,real_cost)

        if x != column_count - 1 and y != 0 and list_main[y - 1][x] not in ["0", "X"] and path =="up":
            best_cost,list_to_remember=pathfinder(list_main, cost1, cost2, cost3,best_cost,list_to_remember, x, y - 1,real_cost)

        if x != column_count - 1 and y != rows_count - 1 and list_main[y + 1][x] not in ["0", "X"] and path =="down":
            best_cost,list_to_remember=pathfinder(list_main, cost1, cost2, cost3,best_cost,list_to_remember, x, y + 1,real_cost)

        if x != column_count - 1 and x != 0 and list_main[y][x - 1] not in ["0", "X"] and path =="left":
            best_cost,list_to_remember=pathfinder(list_main, cost1, cost2, cost3,best_cost,list_to_remember, x - 1, y,real_cost)
    #unmarks the current cell so it can be used for other roues
    list_main[y][x] = "1"
    return best_cost,list_to_remember


###reads the input,extracts the given costs,turns the grid into nested list,finds the row count
def fileReader(input):
    with open(input, "r") as file:
        templist = []
        text_cost = file.readline()
        text_main = file.read()
        text_cost = text_cost.strip()
        text_cost = text_cost.split(" ")
        cost1, cost2, cost3 = int(text_cost[0]), int(text_cost[1]), int(text_cost[2])
        #checks whether input has  \n at the end.If it has,cuts it
        if text_main[-1] == "\n": text_main = text_main[:-1]
        list_main = text_main.split("\n")
        for i in list_main:
            k = i.split(" ")
            templist.append(k)
        list_main=templist
        rows_count = len(list_main)
    return cost1,cost2,cost3,rows_count,list_main


###checks is there any route found,prints the output
def Printer(best_cost,list_last,output):
    with open(output, "w") as file:
        if best_cost ==0:
            file.write("There is no possible route!")
        else:
            result1=f"Cost of the route: {best_cost}\n"
            for i in list_last:
                result1+=" ".join(i)
                result1 +="\n"
            file.write(result1[:-1])


###from the start of the upmost position of the first column to the end of it this function executes path_finder for every starting position
def UpDown(cost1,cost2,cost3,rows_count,list_main):
    #list_last=route of the path with the least cost
    list_last = []
    best_cost = 0
    for i in range(rows_count - 1):
        best_cost,list_last=pathfinder(list_main, cost1, cost2, cost3,best_cost,list_last, 0, i)
    return best_cost,list_last


def main():
    #list_main = given 2D grid in list form
    from sys import argv
    input = argv[1]
    output = argv[2]
    cost1,cost2,cost3,rows_count,list_main=fileReader(input)
    best_cost,list_last=UpDown(cost1,cost2,cost3,rows_count,list_main)
    Printer(best_cost,list_last,output)
if __name__ == "__main__":
    main()