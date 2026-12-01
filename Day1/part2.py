inp=list(open("input.txt").read().splitlines())

freq = {} #initialize anf empty dict
for i in inp:
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] += 1

sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=False) #sort the disctionary by value in ascending order


result = sorted_freq[:3]
print(result) #print res for ur ref

prod=1
for i in result:
    prod *= int(i[0])
print(prod) #print the prod of least 3 freq no and get the star

    