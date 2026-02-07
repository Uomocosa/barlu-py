import numpy as np
import matplotlib.pyplot as plt

# Funzione che calcola i successi da un tiro
def roll_to_success(roll):
    if roll >= 10:
        return 2
    elif roll >= 5:
        return 1
    else:
        return 0

valid_dice = {"0": 0,"d6": 6, "d8": 8, "d10": 10}

print("Calculating the probability of success of a set of dices")
skill_dice = input("Input dice type (0, d6, d8, d10): ").strip()
if skill_dice not in valid_dice:
    print("Not valid dice!")
    exit(1)

bonus = int(input("Input number of Boost (0, 1 or 2): ").strip())
if bonus < 0 or bonus > 2:
    print("Not valid boost!")
    exit(1)

task_complexity = int(input("Input Complexity of the Test (1, 2 or 3): ").strip())
if task_complexity < 1 or task_complexity > 3:
    print("Not valid complexity!")
    exit(1)

nsuccess = [0, 1, 2, 3, 4]
n = [0, 0, 0, 0, 0]

# d12 + no skill dice
if skill_dice == "0":
    for d12 in range(1, 13):
        if bonus == 1 or bonus == 2:
            if d12 == 1:
                result = 0
            else:
                for d12_2 in range(1, 13):
                    result = roll_to_success(d12_2)
        else:
            result = roll_to_success(d12)
        n[result] += 1

# d12 + skill dice (d6, d18, d10)
for d12 in range(1, 13):
    for sd in range(1, valid_dice[skill_dice] + 1):
        if bonus == 1 or bonus == 2:
            if d12 == 1 and sd == 1: # 2 Jam
                result = 0
            elif d12 == 1 and sd != 1: # 1 Jam skill dice
                if roll_to_success(sd) == 0:
                    for sd_2 in range(1, valid_dice[skill_dice] + 1):
                        result = roll_to_success(sd_2)
                else:                    
                    result = roll_to_success(sd)
            elif d12 != 1 and sd == 1: # 1 Jam d12
                if roll_to_success(d12) == 0:
                    for d12_2 in range(1, 13):
                        result = roll_to_success(d12_2)
                else:
                    result = roll_to_success(d12)
            elif d12 != 1 and sd != 1: # no Jam
                if roll_to_success(d12) == 0:
                    for d12_2 in range(1, 13):
                        result = roll_to_success(d12_2) + roll_to_success(sd)
                elif roll_to_success(sd) == 0:
                    for sd_2 in range(1, valid_dice[skill_dice] + 1):
                        result = roll_to_success(d12) + roll_to_success(sd_2)
                if roll_to_success(d12) == 0 and roll_to_success(sd) == 0:
                    if bonus == 1:
                        for d12_2 in range(1, 13):
                            result = roll_to_success(d12_2) + roll_to_success(sd)
                    if bonus == 2:
                        for d12_2 in range(1, 13):
                            for sd_2 in range(1, valid_dice[skill_dice] + 1):
                                result = roll_to_success(d12_2) + roll_to_success(sd_2)
        elif bonus == 0:
            result = roll_to_success(d12) + roll_to_success(sd)
        n[result] += 1

totresult = sum(n)
prob = [x / totresult for x in n]

print("Probability of success:")
for i in range(5):
    print(f"{nsuccess[i]} success: {prob[i]:.4f}")

print(f"Probability of success with complexity {task_complexity}: {sum(prob[task_complexity:]):.4f}")


# Plot
plt.bar(nsuccess, prob)
plt.xlabel('Number of successes')
plt.ylabel('Probability')
plt.title(f'Probability of success (d12 + {skill_dice}, bonus={bonus})')

# Add the height of each bar as a label
for i in range(len(nsuccess)):
    plt.text(nsuccess[i], prob[i], f'{prob[i]:.4f}', ha='center', va='bottom')

plt.show()
