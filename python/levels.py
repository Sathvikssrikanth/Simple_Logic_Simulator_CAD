#Assigns level to gate. level(gate) = max(level of inputs) + 1
from netlist_parser import parse_verilog

def levels(gates, inputs):
    level = {}
    for i in inputs:
        level[i] = 0

    remaining = dict(gates)
    order = []

    while remaining:
        progress = False
        for g in list(remaining.keys()):
            typ, ins = remaining[g]
            ready = True
            for i in ins:
                if i not in level:
                    ready = False
                    break
            if ready:
                lv = 0
                for i in ins:
                    if level[i] > lv:
                        lv = level[i]
                level[g] = lv + 1
                order.append(g)
                del remaining[g]
                progress = True
        if not progress:
            print('warning: circuit has a loop, cant levelize remaining gates')
            break

    return order, level

