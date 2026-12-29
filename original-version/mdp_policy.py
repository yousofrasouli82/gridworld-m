import time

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
                lst[i][j] = round(lst[i][j],2)
    for i in lst:
        print(i)
    print("===========================")

def show2(lst):
    for i in lst:
        print(i)
    print("===========================")


# def show_d():
#     for i in lst_direction:
#         print(i)
#     print("===========================")


# pygame.init()
# cell_size = 10
# width = len(lst[0] * cell_size)
# height = len(lst) * cell_size
# screen = pygame.display.set_mode((width, height))
# pygame.display.set_caption("MDP value iteration")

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


# def utility(x, y, move):
#     l = []
#     if move == "up":
#         if give_neighbor(x, y, "up") != None:
#             x1 = (1 - noise) * discount * give_neighbor(x, y, "up")
#         else:
#             x1 = (1 - noise) * discount * give_self(x, y)
#         l.append(x1)
#         if give_neighbor(x, y, "right") != None:
#             x2 = (noise / 2) * discount * give_neighbor(x, y, "right")
#         else:
#             x2 = (noise / 2) * discount * give_self(x, y)
#         l.append(x2)
#         if give_neighbor(x, y, "left") != None:
#             x3 = (noise / 2) * discount * give_neighbor(x, y, "left")
#         else:
#             x3 = (noise / 2) * discount * give_self(x, y)
#         l.append(x3)
#
#     if move == "right":
#         if give_neighbor(x, y, "right") != None:
#             x1 = (1 - noise) * discount * give_neighbor(x, y, "right")
#         else:
#             x1 = (1 - noise) * discount * give_self(x, y)
#         l.append(x1)
#         if give_neighbor(x, y, "up") != None:
#             x2 = (noise / 2) * discount * give_neighbor(x, y, "up")
#         else:
#             x2 = (noise / 2) * discount * give_self(x, y)
#         l.append(x2)
#         if give_neighbor(x, y, "down") != None:
#             x3 = (noise / 2) * discount * give_neighbor(x, y, "down")
#         else:
#             x3 = (noise / 2) * discount * give_self(x, y)
#         l.append(x3)
#
#     if move == "down":
#         if give_neighbor(x, y, "down") != None:
#             x1 = (1 - noise) * discount * give_neighbor(x, y, "down")
#         else:
#             x1 = (1 - noise) * discount * give_self(x, y)
#         l.append(x1)
#         if give_neighbor(x, y, "right") != None:
#             x2 = (noise / 2) * discount * give_neighbor(x, y, "right")
#         else:
#             x2 = (noise / 2) * discount * give_self(x, y)
#         l.append(x2)
#         if give_neighbor(x, y, "left") != None:
#             x3 = (noise / 2) * discount * give_neighbor(x, y, "left")
#         else:
#             x3 = (noise / 2) * discount * give_self(x, y)
#         l.append(x3)
#
#     if move == "left":
#         if give_neighbor(x, y, "left") != None:
#             x1 = (1 - noise) * discount * give_neighbor(x, y, "left")
#         else:
#             x1 = (1 - noise) * discount * give_self(x, y)
#         l.append(x1)
#         if give_neighbor(x, y, "down") != None:
#             x2 = (noise / 2) * discount * give_neighbor(x, y, "down")
#         else:
#             x2 = (noise / 2) * discount * give_self(x, y)
#         l.append(x2)
#         if give_neighbor(x, y, "up") != None:
#             x3 = (noise / 2) * discount * give_neighbor(x, y, "up")
#         else:
#             x3 = (noise / 2) * discount * give_self(x, y)
#         l.append(x3)
#     f = 0
#     for i in l:
#         f += i
#     return f


# print(utility(2,0,"right"))
# def max_q(x, y):
#     move = ["left", "right", "up", "down"]
#     m = []
#     z = []
#     for i in move:
#         if utility(x, y, i) != 0:
#         # if utility(x, y, i) > -100:
#             m1 = utility(x, y, i)
#             z.append(utility(x, y, i))
#             m2 = i
#             m.append([m1, m2])
#     if len(z) != 0:
#         z1 = max(z)
#         z2 = z.index(z1)
#         return [m[z2][0], m[z2][1]]
#     else:
#         return [0, None]


def max_q(x, y):
    move = ["up", "right", "left", "down"]
    m = []
    z = []
    p = lst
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
    lst1= run_iteration(1)
    # f = lst
    # lst2 = [[0, 5, 0, 1], [0, None, 0, -1], [0, 0, 0, 0]]
    lst2 = run_iteration(1)
    z = 1
    while lst1 != lst2:
        lst1 = lst2
        lst2,x = run_iteration(1)
        z+=1
    return lst1,z



# def policy_iteration():
#     lst_1 = [["u", "u", "u", None], ["u", None, "u", None], ["u", "u", "u", "u"]]
#     lst_2 = [["_", "_", "_", None], ["_", None, "_", None], ["_", "_", "_", "_"]]
#     lst_3 = [["_", "_", "_", None], ["_", None, "_", None], ["_", "_", "_", "_"]]
#     z = 1
#     # print(lst_1==lst_2==lst_3)
#     while lst_1 != lst_2:
#         x, lst_1 = run_iteration(z)
#         x, lst_2 = run_iteration(z + 1)
#         x, lst_3 = run_iteration(z + 2)
#         z += 1
#     while lst_2 != lst_3:
#         x, lst_1 = run_iteration(z)
#         x, lst_2 = run_iteration(z + 1)
#         x, lst_3 = run_iteration(z + 2)
#         z += 1
#     while lst_1 != lst_3:
#         x, lst_1 = run_iteration(z)
#         x, lst_2 = run_iteration(z + 1)
#         x, lst_3 = run_iteration(z + 2)
#         z += 1
#
#     return lst_1, z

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

# z1,z2,z3, v = policy_iteration()
# show(z1)
# show(z2)
# show(z3)
# print(v)
# policy_iteration()


# x, y = run_iteration(100)
# show(x)
# show(y)
# show(run_iteration(100)
# x,y = stop_value()
# show(x)
# print(y)
# show(x)
# print(y)
# x,y = run_iteration(3)
# show(x)
# show(y)
# x,y,z,v = policy_iteration()
# show2(x)
# show2(y)
# show2(z)
# print(v)