import random

def file_to_edges(filename):
    edges = []
    with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
            edges.append(line)
    return edges

def find_vertexlist(edges):
    vertexlist = []
    for edge in edges:
        if edge[0] not in vertexlist:
            vertexlist.append(edge[0])
        if edge[1] not in vertexlist:
            vertexlist.append(edge[1])
    return vertexlist

def find_components(edges,cycle):
    vertexlist = find_vertexlist(edges)
    components = [{i} for i in vertexlist]
    for edge in edges:
        if edge[0] not in cycle and edge[1] not in cycle:
            for component in components:
                if edge[0] in component:
                    comp0 = component
                if edge[1] in component:
                    comp1 = component
            components.remove(comp0)
            if comp1 != comp0:
                components.remove(comp1)
            components.append(comp0.union(comp1))
    components = [list(component) for component in components]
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

def find_core(edges):
    vertexlist = find_vertexlist(edges)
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
                if edge not in new_edges and [edge[1],edge[0]] not in new_edges:
                    new_edges.append(edge)
            edges = new_edges
    return edges

def find_cycle_chord(edges):
    pointer = edges[0][0]
    path = [pointer]
    while True:
        loop = []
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
                if path[-2] in loop:
                    loop.remove(path[-2])
                i = path.index(loop[0])
                j = path.index(loop[1])
                if i<j:
                    return path[i:],[pointer,loop[1]]
                if j<i:
                    return path[j:],[pointer,loop[0]]

def checkcomponent(component,edges):
    todo = set()
    done = set()
    part0 = set()
    part1 = set()
    todo.add(component[0])
    part0.add(component[0])
    while todo != set():
        check = todo.pop()
        if check in part0:
            part = 0
        elif check in part1:
            part = 1
        for edge in edges:
            if edge[0] == check:
                if edge[1] not in done:
                    if part == 0:
                        part1.add(edge[1])
                        todo.add(edge[1])
                    if part == 1:
                        part0.add(edge[1])
                        todo.add(edge[1])
            if edge[1] == check:
                if edge[0] not in done:
                    if part == 0:
                        part1.add(edge[0])
                        todo.add(edge[0])
                    if part == 1:
                        part0.add(edge[0])
                        todo.add(edge[0])
        done.add(check)
    for edge in edges:
        if (edge[0] in part0 and edge[1] in part0) or (edge[0] in part1 and edge[1] in part1):
            return False
    return True

def check_bipartite(components,edges):
    for component in components:
        if not checkcomponent(component,edges):
            return False
    return True

def find_bridges(edges, cycle):
    components = find_components(edges,cycle)
    bridges=[[[],set()] for component in components]
    for edge in edges:
        if edge[0] in cycle and edge[1] in cycle:
            if abs((cycle.index(edge[0])-cycle.index(edge[1]))%len(cycle)) != 1:
                bridges.append([edge,set(edge)])
        else:
            for i in range(len(components)):
                component = components[i]
                if edge[0] in component and edge[1] in component:
                    bridges[i][0].append(edge)
                elif edge[0] in component and edge[1] in cycle:
                    bridges[i][0].append(edge)
                    bridges[i][1].add(edge[1])
                elif edge[1] in component and edge[0] in cycle:
                    bridges[i][0].append(edge)
                    bridges[i][1].add(edge[0])
    brigdes = [bridge for bridge in bridges if bridge != [[],set()]]
    return bridges

def is_planar(edges):
    core = find_core(edges)
    if core == []:
        return True
    else:
        cycle,chord = find_cycle_chord(core)
    bridges = find_bridges(core, cycle)
    interleavegraph = interleave(bridges, cycle)
    if not check_bipartite(find_components(interleavegraph,[]),interleavegraph):
        return False
    else:
        if chord in core:
            core.remove(chord)
        else:
            core.remove([chord[1],chord[0]])
        return is_planar(core)

question = input("Which question do you wish to do? (2, 4, 5, 6, 8, or 9) ")
if question == "2":
    option = input("Input 1 to find components, and 2 to find bridges")
    if option == "1":
        filename = input("File name of graph: ")
        edges = file_to_edges(filename)
        print(find_components(edges,[]))
    elif option == "2":
        filename = input("File name of graph: ")
        edges = file_to_edges(filename)
        cycle = str.split(input("List of vertices of the cycle in order seperated by spaces: "))
        print("The output will list the bridges in the following format:")
        print("[[[list of edges in bridge 1],{set of vertices of attachment in bridge 1}],...]")
        print("with set() if the set of vertices is empty.")
        print(find_bridges(edge,cycle))
    else:
        print("Invalid input")
elif question == "4":
    option = input("Input 1 to find interleave graph, and 2 to check whether a graph is bipartite")
    if option == "1":
        filename = input("File name of graph: ")
        edges = file_to_edges(filename)
        cycle = str.split(input("List of vertices of the cycle in order seperated by spaces: "))
        print(interleave(find_bridges(edges,cycle), cycle))
    elif option == "2":
        filename = input("File name of graph: ")
        edges = file_to_edges(filename)
        components = find_components(edges,[])
        if check_bipartite(components,edges):
            print("The graph is bipartite")
        else:
            print("The graph is not bipartite")
    else:
        print("Invalid input")
elif question == "5":
    filename = input("File name of graph: ")
    edges = file_to_edges(filename)
    print(find_core(edges))
elif question == "6":
    filename = input("File name of graph: ")
    edges = file_to_edges(filename)
    core = find_core(edges)
    if core != edges:
        print("The core is the following:")
        print(find_core(edges))
    cycle,chord = find_cycle_chord(core)
    print("The cycle is the following:")
    print(cycle)
    print("The chord is the following:")
    print(chord)
elif question == "8":
    filename = input("File name of graph: ")
    edges = file_to_edges(filename)
    if is_planar(edges):
        print("The graph is planar")
    else:
        print("The graph is not planar")
elif question == "9":
    option = input("Input 1 to output a single random maximal graph into a file, and 2 to check when the first violations occur during the generation process for multiple graphs: ")
    if option == "1":   
        n = int(input("How many vertices should the random maximal graph have? "))
        output_name = input("Output file name: ")
        order = []
        for i in range(n):
            for j in range(i):
                order.append([i,j])
        random.shuffle(order)
        graph = []
        for i in range(len(order)):
            if is_planar(graph+[order[i]]):
                graph.append(order[i])
            if i%100 == 0:
                print("Progress:",i,"edges out of",(n*(n-1)//2))
        print("The graph has been generated. The graph has the following amount of edges: ")
        print(len(graph))
        with open(output_name, "w") as file:
            for edge in graph:
                file.write(str(edge[0]+1)+" "+str(edge[1]+1) + "\n")
    elif option == "2":
        n = int(input("How many vertices should the graph have? "))
        k = int(input("How many graphs to generate? "))
        for iteration in range(k):
            order = []
            for i in range(n):
                for j in range(i):
                    order.append([i,j])
            random.shuffle(order)
            graph = []
            for i in range(len(order)):
                if is_planar(graph+[order[i]]):
                    graph.append(order[i])
                else:
                    print(i)
                    break
    else:
        print("Invalid input")
else:
    print("Invalid input")

    

        
    

