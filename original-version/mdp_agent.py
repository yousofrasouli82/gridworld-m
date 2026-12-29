import time
import random


lst = [[0, 0, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]]
# lst2 = lst.copy()
# lst2 = [[0, 0, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]]
# lst = [[0.0, 0.0, 0.7200000000000001, 1],[0.0, None, 0.0, -1],[0.0, 0.0, 0.0, 0.0]]
# lst_direction = [["u", "u", "u", None], ["u", None, "u", None], ["u", "u", "u", "u"]]
noise = 0.2
discount = 0.9
reward = 0


def show(lst):
    for i in range(len(lst)):
        for j in range(len(lst[i])):
            if lst[i][j] != None:
                lst[i][j] = round(lst[i][j], 2)
    for i in lst:
        print(i)
    print("===========================")


def show2(lst):
    for i in lst:
        print(i)
    print("===========================")
# show2(lst)

# def show_d():
#     for i in lst_direction:
#         print(i)
#     print("===========================")

# show(lst)
def give_neighbor(x, y, move):
    if x == 0 and move == "left":
        return None
    if y == 0 and move == "up":
        return None
    if y == 2 and move == "down":
        return None
    if x == 3 and move == "right":
        return None
    if x == 0 and y == 1 and move == "right":
        return None
    if x == 2 and y == 1 and move == "left":
        return None
    if x == 1 and y == 2 and move == "up":
        return None
    if x == 1 and y == 0 and move == "down":
        return None
    if move == "right":
        return lst[y][x + 1]
    if move == "left":
        return lst[y][x - 1]
    if move == "up":
        return lst[y - 1][x]
    if move == "down":
        return lst[y + 1][x]
# show(lst)
# print(give_neighbor(1,0,"down"))

def give_self(x, y):
    return lst[y][x]


# print(give_self(3,1))
# print(give_neighbor(0,1,"right"))
def utility(x, y, move):
    l = []
    if move == "up":
        if give_neighbor(x, y, "up") != None:
            x1 = ((1 - noise) * (reward + (discount * give_neighbor(x, y, "up"))))
        else:
            x1 = ((1 - noise) * (reward + (discount * give_self(x, y))))
        l.append(x1)
        if give_neighbor(x, y, "right") != None:
            x2 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "right"))))
        else:
            x2 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x2)
        if give_neighbor(x, y, "left") != None:
            x3 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "left"))))
        else:
            x3 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x3)

    if move == "right":
        if give_neighbor(x, y, "right") != None:
            x1 = ((1 - noise) * (reward + (discount * give_neighbor(x, y, "right"))))
        else:
            x1 = ((1 - noise) * (reward + (discount * give_self(x, y))))
        l.append(x1)
        if give_neighbor(x, y, "up") != None:
            x2 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "up"))))
        else:
            x2 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x2)
        if give_neighbor(x, y, "down") != None:
            x3 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "down"))))
        else:
            x3 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x3)

    if move == "down":
        if give_neighbor(x, y, "down") != None:
            x1 = ((1 - noise) * (reward + (discount * give_neighbor(x, y, "down"))))
        else:
            x1 = ((1 - noise) * (reward + (discount * give_self(x, y))))
        l.append(x1)
        if give_neighbor(x, y, "right") != None:
            x2 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "right"))))
        else:
            x2 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x2)
        if give_neighbor(x, y, "left") != None:
            x3 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "left"))))
        else:
            x3 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x3)

    if move == "left":
        if give_neighbor(x, y, "left") != None:
            x1 = ((1 - noise) * (reward + (discount * give_neighbor(x, y, "left"))))
        else:
            x1 = ((1 - noise) * (reward + (discount * give_self(x, y))))
        l.append(x1)
        if give_neighbor(x, y, "down") != None:
            x2 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "down"))))
        else:
            x2 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x2)
        if give_neighbor(x, y, "up") != None:
            x3 = ((noise / 2) * (reward + (discount * give_neighbor(x, y, "up"))))
        else:
            x3 = ((noise / 2) * (reward + (discount * give_self(x, y))))
        l.append(x3)
    f = 0
    for i in l:
        f += i
    return f


def max_q(x, y):
    move = ["up", "right", "left", "down"]
    m = []
    z = []
    # p = lst
    for i in move:
        # if utility(x, y, i) != 0:
        # if utility(x, y, i) > -100:
        m1 = utility(x, y, i)
        z.append(utility(x, y, i))
        m2 = i
        m.append([m1, m2])
    if len(z) != 0:
        z1 = max(z)
        z2 = z.index(z1)
        # if z1 == give_self(x,y):
        #     return [m[z2][0],None]
        return [m[z2][0], m[z2][1]]
    # else:
    #     return [0, None]
    # m.append[(utility(x,y,i)),move]

    # return max(m)


# lst2 = lst.copy()
# print(max_q(2,1))
def jabejayi():
    global lst
    lst_direction = [["u", "u", "u", None], ["u", None, "u", None], ["u", "u", "u", "u"]]
    lst2 = [[0, 0, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]]
    f = lst_direction
    x = lst
    x2 = lst2
    block = [(0, 0), (1, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2), (3, 2)]
    for i in block:
        # lst2[i[1]][i[0]] = round(max_q(i[0], i[1])[0], 2)
        lst2[i[1]][i[0]] = max_q(i[0], i[1])[0]
        if max_q(i[0], i[1])[1] != None:
            lst_direction[i[1]][i[0]] = max_q(i[0], i[1])[1]
    lst = lst2
    # for i in range(len(lst)):
    #     lst2[i] = lst[i]
    return lst, lst_direction


def run_iteration(x):
    for i in range(x):
        x, y = jabejayi()
    return x, y


def stop_value():
    # global lst
    lst1, x = run_iteration(1)
    # f = lst
    # lst2 = [[0, 5, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]]
    lst2, x = run_iteration(1)
    z = 1
    while lst1 != lst2:
        lst1 = lst2
        lst2, x = run_iteration(1)
        z += 1
    return lst1, x, z


def policy_iteration():
    lst_1 = [["u", "u", "u", None], ["u", None, "u", None], ["u", "u", "u", "u"]]
    lst_2 = [["_", "_", "_", None], ["_", None, "_", None], ["_", "_", "_", "_"]]
    lst_3 = [["_", "_", "_", None], ["_", None, "_", None], ["_", "_", "_", "_"]]
    z = 1
    # print(lst_1==lst_2==lst_3)
    while lst_1 != lst_2 or lst_1 != lst_3 or lst_3 != lst_2:
        x, lst_1 = run_iteration(z)
        x, lst_2 = run_iteration(z + 1)
        x, lst_3 = run_iteration(z + 2)
        z += 1

    return lst_1, lst_2, lst_3, z


def utility_dot(x, y):
    x1 = x
    y1 = y
    f = 0
    lnum, lmove, k = stop_value()
    d = lmove[y1][x1]
    u = round(give_self(x, y), 2)
    while f != 1 and f != -1:
        d = lmove[y1][x1]
        f = give_neighbor(x1, y1, d)
        u += round(f, 2)
        if d == "up":
            y1 -= 1
        elif d == "down":
            y1 += 1
        elif d == "right":
            x1 += 1
        elif d == "left":
            x1 -= 1
    # u += round(give_neighbor(x1, y1, d), 2)
    return round(u, 2)


# print(utility_dot(1,2))


# def agent(x,y,noise):
#     # chance = random.randint(1,10)
#     x1 = x
#     y1 = y
#     lnum,lmove,k = stop_value()
#     d = lmove[y1][x1]
#     u = round(give_self(x,y),2)
#
#     while give_neighbor(x1,y1,d) != 1 and give_neighbor(x1,y1,d) != -1:
#         d = lmove[y1][x1]
#         chance = random.randint(1, 10)
#         # chance = 1
#         if d == "up":
#             if chance == 9:
#                 d = "left"
#             if chance == 10:
#                 d = "right"
#         if d == "down":
#             if chance == 9:
#                 d = "left"
#             if chance == 10:
#                 d = "right"
#         if d == "left":
#             if chance == 9:
#                 d = "up"
#             if chance == 10:
#                 d = "down"
#         if d == "right":
#             if chance == 9:
#                 d = "up"
#             if chance == 10:
#                 d = "down"
#         f = give_neighbor(x1,y1,d)
#         if f == None:
#             f = give_self(x1,y1)
#         u += f
#         if give_neighbor(x1,y1,d) != None:
#             if d == "up":
#                 y1 -= 1
#             elif d == "down":
#                 y1 += 1
#             elif d == "right":
#                 x1 += 1
#             elif d == "left":
#                 x1 -= 1
#
#     u+= round(give_neighbor(x1,y1,d),2)
#     # print(u)
#     return round(u,2)



def agent(x, y, noise):
    # chance = random.randint(1,10)
    x1 = x
    y1 = y
    lnum, lmove, k = stop_value()
    d = lmove[y1][x1]
    u = round(give_self(x, y), 2)
    f = 0
    # v = 0
    while f != 1 and f != 1:
        d = lmove[y1][x1]
        # chance = random.randint(1, 10)
        chance = random.random()
        # chance = 1
        if d == "up":
            if chance <= noise:
                if chance < noise / 2:
                    d = "left"
                else:
                    d = "right"
        if d == "down":
            if chance <= noise:
                if chance < noise / 2:
                    d = "left"
                else:
                    d = "right"
        if d == "left":
            if chance <= noise:
                if chance < noise / 2:
                    d = "up"
                else:
                    d = "down"
        if d == "right":
            if chance <= noise:
                if chance < noise / 2:
                    d = "up"
                else:
                    d = "down"
        v = give_neighbor(x1, y1, d)
        f = give_neighbor(x1, y1, d)
        if f == None:
            f = give_self(x1, y1)
        u += f
        if f == 1 or f == -1:
            return round(u,2)
        if give_neighbor(x1, y1, d) != None:
            if d == "up":
                y1 -= 1
            elif d == "down":
                y1 += 1
            elif d == "right":
                x1 += 1
            elif d == "left":
                x1 -= 1

    u += round(give_neighbor(x1, y1, d), 2)
    # print(u)
    return round(u, 2)


# for i in range(10):
# print(agent(1,2))

def diff_agent(x, y, noise, n):
    # global lst
    # lst = [[0, 0, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]]
    dot = utility_dot(x, y)
    p = 0
    for i in range(n):
        p += agent(x, y, noise)
    p = p / n
    return abs(round(dot - p,2))


# x = diff_agent(1, 2, 0,100)
# y = diff_agent(1,2,0.9,100)
# print(x,y)
# print(diff_agent(1,2,0.2,10))
# print(agent(1,2,0.2))
# y = utility_dot(1,2)
# print(y)
# x = agent(1, 2, 0)
# print(x)
# print(round(diff_agent(1,2,0.9,100),2))
# print(diff_agent(3,2,0.9,100))
# print(diff_agent(3,2,0,100))
# print(agent(3,2,0))
# print(utility_dot(3, 2))
# print(diff_agent(0,2,0,100))
# print(utility_dot(2,0))
# print(agent(3,2,0),utility_dot(3,2))
# print(round(diff_agent(2,2,0.2,100),10))
# show(lst)
# x,y = run_iteration(100)
# show(x)
# show2(y)
#
# x,y,z = stop_value()
# show(x)
# show2(y)
# print(z)
# print(utility_dot(2,0))
# x,y,z,k = policy_iteration()
# show2(x)
# show2(y)
# show2(z)
# print(k)
# x,y = run_iteration()
# show(x)
# print(utility_dot(2,0))
# print(agent(2,0,0.8))
# print(diff_agent(2,2,0.9,100))