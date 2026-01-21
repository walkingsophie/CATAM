filename = input("File name of graph: ")
polygon = str.split(input("List of vertices of the cycle in order seperated by spaces: "))

def find_vertexlist(filename):
    vertexlist = []
    with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
            if line[0] not in vertexlist:
                vertexlist.append(line[0])
            if line[1] not in vertexlist:
                vertexlist.append(line[1])
    return vertexlist

def findcomponents(filename,polygon):
    vertexlist = find_vertexlist(filename)
    components = [[i] for i in vertexlist]
    with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
            if line[0] not in polygon and line[1] not in polygon:
                for i in reversed(range(len(components))):
                    component = components[i]
                    if line[0] in component:
                        comp0 = component
                        del components[i]
                    elif line[1] in component:
                        comp1 = component
                        del components[i]
                components.append(comp0+list(set(comp1)-set(comp0)))
    return components

def checkinterleave(bridge1, bridge2, cycle):
    counter1212 = 0
    counter2121 = 0
    counterboth = 0
    for vertex in cycle:
        if vertex in bridge1 and vertex in bridge2:
            counter1212 += 1
            counter2121 += 1
            counterboth += 1
        elif vertex in bridge1:
            if counter1212 == 0 or counter1212 == 2:
                counter1212 += 1
            if counter2121 == 1 or counter2121 == 3:
                counter2121 += 1
        elif vertex in bridge2:
            if counter1212 == 1 or counter1212 == 3:
                counter1212 += 1
            if counter2121 == 0 or counter2121 == 2:
                counter2121 += 1
    return counterboth >= 3 or counter1212 >= 4 or counter2121 >= 4

def interleave(bridges, cycle):
    interleavegraph = []
    for i in range(len(bridges)):
        for j in range(len(bridges)):
            if checkinterleave(bridges[i][1], bridges[j][1], cycle) and i != j:
                interleavegraph.append([i,j])
    return interleavegraph
    

components = findcomponents(filename,polygon)
components = [component for component in components if component[0] not in polygon]
bridges=[[[],set()] for component in components]
with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
            for i in range(len(components)):
                component = components[i]
                if line[0] in component and line[1] in component:
                    bridges[i][0].append(line)
                elif line[0] in component and line[1] in polygon:
                    bridges[i][0].append(line)
                    bridges[i][1].add(line[1])
                elif line[1] in component and line[0] in polygon:
                    bridges[i][0].append(line)
                    bridges[i][1].add(line[0])
brigdes = [bridge for bridge in bridges if i != [[],set()]]
interleavegraph = interleave(bridges, polygon)
print(interleavegraph)
