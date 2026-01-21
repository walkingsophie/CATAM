import numpy as np
import math
import matplotlib.pyplot as plt

filename = input("File name of graph: ")
polygon = str.split(input("List of vertices of the cycle in order seperated by spaces: "))

vertexlist = []
with open(filename) as file:
    for line in file:
        line = str.split(line.rstrip())
        if line[0] not in vertexlist:
            vertexlist.append(line[0])
        if line[1] not in vertexlist:
            vertexlist.append(line[1])
size = len(vertexlist)


x_array = np.zeros((size,size))
x_res = np.zeros(size)
y_res = np.zeros(size)
with open(filename) as file:
    for line in file:
        line = [int(x)-1 for x in str.split(line.rstrip())]
        if str(line[0]+1) not in polygon:
            x_array[line[0],line[1]] = 1
        if str(line[1]+1) not in polygon:
            x_array[line[1],line[0]] = 1
x_sums = x_array.sum(axis=1)
x_sums[x_sums == 0] = 1
normal_x = x_array / x_sums[:, np.newaxis]
np.fill_diagonal(normal_x, -1)
corner_count = len(polygon)
for i in range(corner_count):
    x_res[int(polygon[i])-1] = -math.cos(2*math.pi*i/corner_count)
    y_res[int(polygon[i])-1] = -math.sin(2*math.pi*i/corner_count)
x_pos = np.linalg.solve(normal_x, x_res)
y_pos = np.linalg.solve(normal_x, y_res)
plt.plot(x_pos,y_pos, 'ro')
ax = plt.gca()
ax.set_xlim([-1.1, 1.1])
ax.set_ylim([-1.1, 1.1])
with open(filename) as file:
    for line in file:
        line = [int(x)-1 for x in str.split(line.rstrip())]
        plt.plot([x_pos[line[0]],x_pos[line[1]]], [y_pos[line[0]],y_pos[line[1]]], 'ro-')
plt.show()
