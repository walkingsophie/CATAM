filename = input("File name of graph: ")
polygon = str.split(input("List of vertices of the cycle in order seperated by spaces: "))
print("The output will list the bridges in the following format:")
print("[[[list of edges in bridge 1],{set of vertices of attachment in bridge 1}],...]")
print("with set() if the set of vertices is empty.")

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
print(bridges)
