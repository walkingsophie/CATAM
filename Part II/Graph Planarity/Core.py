filename = input("File name of graph: ")
def file_to_list(filename):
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
        edges = list(dict.fromkeys(edges))
        
                    

print(find_core(file_to_list(filename),find_vertexlist(filename)))
