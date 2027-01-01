def spiral(mapping:list[list]):
    """Only allows cubic mappings"""
    cl = len(mapping)
    print(cl**2)
    cm = round((cl-1)/2)
    dr = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    drnum = 0
    movquan = range(cl*2-1)

    cor = (cm, cm)
    rturn = []

    movlen = []
    tmovlen = range(1, cl+1)
    for i in tmovlen:
        if i == tmovlen[-1]:
            movlen.append(i)
        else:
            movlen.append(i)
            movlen.append(i)

    for i in movlen:
        ddr = dr[drnum]

        for _ in range(i):
            rturn.append(mapping[cor[0]][cor[1]])
            cor = (cor[0] + ddr[0], cor[1] + ddr[1])

        drnum = (drnum + 1) % 4
    return rturn

mapping1616 = [[(x,y) for x in range(-16, 17)] for y in range(-16, 17)]

sp = spiral(mapping1616)

#with open("s1616map", "w") as f:
#    f.write("[\n")
#    for s in sp:
#        f.write(f"{s},\n")
#    f.write("]")

print(len(sp))

#print("[")
#for s in sp:
#    print(s)
#print("]")

#mapping = [
#    [(5, 5), (4, 5), (3, 5), (2, 5), (1, 5), (0, 5), (-1, 5), (-2, 5), (-3, 5), (-4, 5), (-5, 5)],
#    [(5, 4), (4, 4), (3, 4), (2, 4), (1, 4), (0, 4), (-1, 4), (-2, 4), (-3, 4), (-4, 4), (-5, 4)],
#    [(5, 3), (4, 3), (3, 3), (2, 3), (1, 3), (0, 3), (-1, 3), (-2, 3), (-3, 3), (-4, 3), (-5, 3)],
#    [(5, 2), (4, 2), (3, 2), (2, 2), (1, 2), (0, 2), (-1, 2), (-2, 2), (-3, 2), (-4, 2), (-5, 2)],
#    [(5, 1), (4, 1), (3, 1), (2, 1), (1, 1), (0, 1), (-1, 1), (-2, 1), (-3, 1), (-4, 1), (-5, 1)],
#    [(5, 0), (4, 0), (3, 0), (2, 0), (1, 0), (0, 0), (-1, 0), (-2, 0), (-3, 0), (-4, 0), (-5, 0)],
#    [(5, -1),(4, -1),(3, -1),(2, -1),(1, -1),(0, -1),(-1, -1),(-2, -1),(-3, -1),(-4, -1),(-5, -1)],
#    [(5, -2),(4, -2),(3, -2),(2, -2),(1, -2),(0, -2),(-1, -2),(-2, -2),(-3, -2),(-4, -2),(-5, -2)],
#    [(5, -3),(4, -3),(3, -3),(2, -3),(1, -3),(0, -3),(-1, -3),(-2, -3),(-3, -3),(-4, -3),(-5, -3)],
#    [(5, -4),(4, -4),(3, -4),(2, -4),(1, -4),(0, -4),(-1, -4),(-2, -4),(-3, -4),(-4, -4),(-5, -4)],
#    [(5, -5),(4, -5),(3, -5),(2, -5),(1, -5),(0, -5),(-1, -5),(-2, -5),(-3, -5),(-4, -5),(-5, -5)]
#]
#mapping2 = []
#for r in mapping[1:10]:
#    tvl = []
#    for c in r[1:10]:
#        tvl.append(c)
#    mapping2.append(tvl)
#
#for r in mapping2:
#    print(r)
#
#mapping3 = []
#for r in mapping[2:9]:
#    tvl = []
#    for c in r[2:9]:
#        tvl.append(c)
#    mapping3.append(tvl)
#
#for r in mapping3:
#    print(r)
#
#sp = spiral(mapping3)
#for s in sp:
#    print(s)
#print(len(sp))