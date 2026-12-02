with open("input.txt") as f:
    lignes = f.read().strip().splitlines()


############ PART 1 ############ 

### Identify the three most commun IDs int the input.txt file 


dic = dict()

for num in lignes:
    if num in dic:
        dic[num] += 1
    else:
        dic[num] = 1


# Couple (key, value) in desc order 
top = sorted(dic.items(), key=lambda x:x[1], reverse=True)[:3]

result = [ int(top[i][0]) for i in range(len(top))]
#Debug
print(result)

mult = result[0] * result[1] * result[2]
print(mult)

############ PART 2 ############

bottom = sorted(dic.items(), key=lambda x:x[1], reverse=False)[:3]

result_bottom = [ int(bottom[i][0]) for i in range(len(bottom))]
print(result_bottom)

mult_bottom = result_bottom[0] * result_bottom[1] * result_bottom[2]
print(mult_bottom)
