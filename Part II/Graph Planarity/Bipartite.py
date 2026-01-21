filename = input("File name of graph: ")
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

def findcomponents(filename):
    vertexlist = find_vertexlist(filename)
    components = [[i] for i in vertexlist]
    with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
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
def checkcomponent(component,filename):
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
        with open(filename) as file:
            for line in file:
                line = str.split(line.rstrip())
                if line[0] == check:
                    if line[1] not in done:
                        if part == 0:
                            part1.add(line[1])
                            todo.add(line[1])
                        if part == 1:
                            part0.add(line[1])
                            todo.add(line[1])
                if line[1] == check:
                    if line[0] not in done:
                        if part == 0:
                            part1.add(line[0])
                            todo.add(line[0])
                        if part == 1:
                            part0.add(line[0])
                            todo.add(line[0])
        done.add(check)
    with open(filename) as file:
        for line in file:
            line = str.split(line.rstrip())
            if (line[0] in part0 and line[1] in part0) or (line[0] in part1 and line[1] in part1):
                return False
    return True

def checkbipartite(components,filename):
    for component in components:
        if not checkcomponent(component,filename):
            return False
    return True

components = findcomponents(filename)
print(checkbipartite(components,filename))
