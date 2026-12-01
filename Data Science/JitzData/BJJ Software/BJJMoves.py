import regex as re


with open("10 Years of Jiu Jitsu BJJ Journal.txt") as file:
    lines = file.readlines()

#with open("BJJMoves.txt", 'w') as store:
days = {}
for line in lines:
    if re.match('        [0-9]/[0-9][0-9]', line):
        line = line.strip()
        #store.writelines(line +'\n')
        date,moves = line.split(' - ')
        days[date] = moves.split('; ')
                
#use tree for same moves in different positions
#Armbars, D'arce, Triangle, Kimura, Americana, RNC, 
#Scissor Sweep, Hip Bump Sweep
moves = {}

moves_used = sum(days.values(), [])
attacks = ["Armbar", "D'Arce", "Triangle", "Kimura", "Americana", 
            "RNC", "Scissor Sweep", "Hip Bump Sweep"]

for move in moves_used:
        for attack in attacks:
            if attack in move:
                if attack not in moves.keys():
                    moves[attack] = 1
                    #moves[attack] = 1
                    break
                elif attack in moves.keys():
                    moves[attack] += 1
                    break        
        if move not in moves.keys():
            moves[move] = 1
        elif move in moves.keys() and move not in attacks:
            moves[move] += 1


ordered_moves = sorted(moves.items(), key=lambda x:x[1])

for item in ordered_moves:
    if item[1] == 1:
        print(item)

with open('BJJMoves.txt', 'w') as store:
    for move in ordered_moves:
        move = str(move)
        store.writelines(move + '\n')