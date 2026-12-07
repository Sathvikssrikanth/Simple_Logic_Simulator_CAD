# evaluates each gate in level order and returns value of every signal
from netlist_parser import parse_verilog
from levels import levels

def eval_gate(typ, in_vals):
    if typ == 'AND':
        result = True
        for v in in_vals:
            if not v:
                result = False
        return result
    elif typ == 'OR':
        result = False
        for v in in_vals:
            if v:
                result = True
        return result
    elif typ == 'NOT':
        return not in_vals[0]
    elif typ == 'BUF':
        return in_vals[0]
    elif typ == 'NAND':
        result = True
        for v in in_vals:
            if not v:
                result = False
        return not result
    elif typ == 'NOR':
        result = False
        for v in in_vals:
            if v:
                result = True
        return not result
    elif typ == 'XOR':
        count = 0
        for v in in_vals:
            if v:
                count = count + 1
        return (count % 2) == 1
    elif typ == 'XNOR':
        count = 0
        for v in in_vals:
            if v:
                count = count + 1
        return (count % 2) == 0
    else:
        print('unknown gate type:', typ)


def simulate(gates, order, input_vector):
    values = dict(input_vector)

    for g in order:
        typ, ins = gates[g]
        in_vals = []
        for i in ins:
            in_vals.append(values[i])
        values[g] = eval_gate(typ, in_vals)

    return values

    print('inputs :', test_vector)
    for o in outputs:
        print(o, '=', result[o])
