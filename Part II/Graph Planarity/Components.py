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
print(findcomponents(filename))
