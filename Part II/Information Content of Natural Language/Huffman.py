from collections import Counter

def add_keyword(bit,occurrence,keywords):
    for message in occurrence[0]:
        if message not in keywords:
            keywords[message] = bit
        else:
            keywords[message] = bit + keywords[message]
    return keywords

def combine(occurrence1,occurrence0):
    return (occurrence1[0].union(occurrence0[0]),occurrence1[1]+occurrence0[1])

def insert_occurrence(combination,occurrences):
    insert_count = combination[1]
    for i in range(len(occurrences)):
        if insert_count > occurrences[i][1]:
            return occurrences.insert(i,combination)
    return occurrences.append(combination)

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
raw_occurrences = Counter(data).most_common()
occurrences = []
for occurrence in raw_occurrences:
    occurrences.append(({occurrence[0]},occurrence[1]))
original_occurrences = raw_occurrences
keywords = {}
while len(occurrences) >= 2:
    keywords = add_keyword("0",occurrences[-1],keywords)
    keywords = add_keyword("1",occurrences[-2],keywords)
    combination = combine(occurrences[-1],occurrences[-2])
    occurrences = occurrences[:-2]
    occurrence = insert_occurrence(combination,occurrences)

print("List of segments and the corresponding codewords:")
print(keywords)

average_length = 0

for occurrence in original_occurrences:
    average_length+=len(keywords[occurrence[0]])*occurrence[1]/message_count

print("Average codeword length per message is:")
print(average_length/n)
            
    
    
