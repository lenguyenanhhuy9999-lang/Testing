# 1. Đường dẫn đến file
import numpy as np
import matplotlib.pyplot as plt

file = open('EPL_2018_2019.csv', mode='r', encoding='utf-8')
raw = file.readlines()
header = raw[0]
data = raw[1:]
# filter data, only keep desired info
n_rows = len(data)
print(n_rows)
desired_indexes = [4, 5, 7, 12, 13]
selected_info = []
for i in range(n_rows):
    row = data[i].rstrip('\n').split(',')
    # print(row)
    selected_info.append([row[i] for i in desired_indexes])
print(selected_info)


def get_match(team, round):
    for i in range(n_rows):
        if selected_info[i][2] == str(round) and (selected_info[i][0] == team or selected_info[i][1] == team):
            match = selected_info[i]
    return match


def get_match_result(team, round):
    match = get_match(team, round)
    # print(match)
    is_home = 0  # False
    home_score = int(match[3])
    away_score = int(match[4])
    if match[0] == team:
        is_home = 1  # True
    if home_score > away_score:
        if is_home:
            point = 3;
            status = "won"
        else:
            point = 0;
            status = "lost"
    if home_score < away_score:
        if is_home:
            point = 0;
            status = "lost"
        else:
            point = 3;
            status = "won"
    if home_score == away_score:
        point = 1;
        status = "draw"
    return point, f"{team} {status}"


team = "Manchester United"
print(get_match_result(team, 6))
def get_point(team):
    points = [0]
    for i in range(1,39):
        points.append(points[-1] + get_match_result(team,i)[0])
    return points

score = get_point("Manchester United")
round = list(range(39))
plt.plot(round, score, '--o')
plt.xlabel("Round")
plt.ylabel("Point")





