
# import random
# netflix_matrix_boring_numbers=[[0]*10 for _ in range(10)]
# The_Hat_of_Doom=[(i,j) for i in range(10) for j in range(10)]
# mine_list=[]
# mines = 0
# for x in range(10):
#     a = random.randint(0,99-mines)
#     i, j = The_Hat_of_Doom[a]
#     mines+=1

#     netflix_matrix_boring_numbers[i][j] = 9
#     mine_list.append(The_Hat_of_Doom[a])
#     del The_Hat_of_Doom[a]

# for i in range(10):
#     for j in range(10):
#         if netflix_matrix_boring_numbers[i][j]==9:
#             continue
#         for ii in range(-1,+2):
#             for jj in range(-1,+2):
#                 if 0<= i+ii < 10 and  0<= j+jj < 10 and netflix_matrix_boring_numbers[i+ii][j+jj] == 9:
#                     netflix_matrix_boring_numbers[i][j] += 1
# for x in netflix_matrix_boring_numbers:
#     print(*x)
# print(mine_list)   
DIR = ((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1))
import random
netflix_matrix_boring_numbers=[[0]*12 for _ in range(12)]
The_Hat_of_Doom=[(i,j) for i in range(1, 11) for j in range(1, 11)]
mine_list=[]
mines = 0
for x in range(10):
    a = random.randint(0,99-mines)
    i, j = The_Hat_of_Doom[a]
    mines+=1

    netflix_matrix_boring_numbers[i][j] = 9
    mine_list.append(The_Hat_of_Doom[a])
    del The_Hat_of_Doom[a]

for i in range(1,11):
    for j in range(1,11):
        if netflix_matrix_boring_numbers[i][j]==9:
            continue
        for dx,dy in DIR:
            ii,jj = dx+i, dy+j
            if netflix_matrix_boring_numbers[ii][jj] == 9:
                netflix_matrix_boring_numbers[i][j] += 1 
for x in netflix_matrix_boring_numbers:
    print(*x)
print(mine_list)    
