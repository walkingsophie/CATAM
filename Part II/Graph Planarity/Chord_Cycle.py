filename = input("File name of graph: ")
def file_to_edges(filename):
    edges = []
    with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
            edges.append(line)
    return edges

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

def find_core(edges,vertexlist):
    old_core = []
    while edges != old_core:
        old_core = edges
        for vertex in vertexlist:
            counter = 0
            targets = []
            matches = []
            for i in range(len(edges)):
                edge = edges[i]
                if vertex == edge[0]:
                    counter += 1
                    matches.append(i)
                    targets.append(edge[1])
                elif vertex == edge[1]:
                    counter += 1
                    matches.append(i)
                    targets.append(edge[0])
            if counter == 1:
                del edges[(matches[0])]
            elif counter == 2:
                del edges[(matches[1])]
                del edges[(matches[0])]
                edges.append(targets)
            new_edges = list()
            for edge in edges:
                if edge not in new_edges:
                    new_edges.append(edge)
            edges = new_edges
    return edges

def find_cycle_chord(edges):
    pointer = edges[0][0]
    path = [pointer]
    while True:
        loop = []
        print(path)
        for edge in edges:
            if edge[0] == pointer:
                if edge[1] in path:
                    loop.append(edge[1])
                else:
                    pointer = edge[1]
                    path.append(pointer)
                    break
            elif edge[1] == pointer:
                if edge[0] in path:
                    loop.append(edge[0])
                else:
                    pointer = edge[0]
                    path.append(pointer)
                    break
                
            if len(loop) == 3:
                loop.remove(path[-2])
                i = path.index(loop[0])
                j = path.index(loop[1])
                if i<j:
                    return [path[i:],[pointer,loop[1]]]
                if j<i:
                    return [path[j:],[pointer,loop[0]]]
        

core = find_core(file_to_edges(filename),find_vertexlist(filename))
if core == []:
    print("Empty Core")
else:
    print(core)
    print(find_cycle_chord(core))
