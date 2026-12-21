scores = []
n = int(input("No. of scores? "))
for i in range(n):
    score = int(input("Score: "))
    scores.append(score)
avg = sum(scores) / len(scores)
print(f"Average: {avg}")