from collections import Counter
import math

n = int(input("Segmentation length: "))

file_name = "data.txt"
data=[]
with open(file_name) as file:
    for line in file:
        line_contents=line.split()
        for word in line_contents:
            if word != "" and word != "-1":
                data.append(word)
data = list(zip(*[iter(data)]*n))
message_count = len(data)
occurrences = Counter(data).most_common()
entropy = 0
shannon_length = 0
for message in occurrences:
    entropy += message[1]/message_count*(-math.log(message[1]/message_count,2))
    shannon_length += message[1]/message_count*math.ceil(-math.log(message[1]/message_count,2))
print("The entropy is " + str(entropy))
print("The entropy per message is " + str(entropy/n))
print("The average codeword length with Shannon-Fano encoding is " + str(shannon_length))
print("The average codeword length per message with Shannon-Fano encoding is " + str(shannon_length/n))
print("Number of occurances of each letter:" )
print(occurrences)
