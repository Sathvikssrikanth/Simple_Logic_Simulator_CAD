from netlist_parser import parse_verilog
from levels import levels
from simulator import simulate

netlist_file = 'alu_netlist.v'

inputs, outputs, gates = parse_verilog(netlist_file)
order, level = levels(gates, inputs)

out = open('output.txt', 'w')

out.write('circuit inputs: ' + str(inputs) + '\n')
out.write('circuit outputs: ' + str(outputs) + '\n')
out.write('eval order: ' + str(order) + '\n')
out.write('\n')

print('circuit inputs:', inputs)
print('circuit outputs:', outputs)
print('eval order:', order)
print('')

# read test vectors from file, each line is a binary string
# position of each char matches order of inputs list (A, B, Sel)
test_vectors = []
f = open('input_vectors.txt')
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()
    if line == '':
        continue
    tv = {}
    for idx in range(len(inputs)):
        name = inputs[idx]
        ch = line[idx]
        if ch == '1':
            tv[name] = True
        else:
            tv[name] = False
    test_vectors.append(tv)

for tv in test_vectors:
    result = simulate(gates, order, tv)

    tv_str = ''
    for idx in range(len(inputs)):
        name = inputs[idx]
        if tv[name]:
            tv_str = tv_str + name + '=1 '
        else:
            tv_str = tv_str + name + '=0 '

    out.write('inputs: ' + tv_str + '\n')
    print('inputs:', tv_str)
    for o in outputs:
        if result[o]:
            val = '1'
        else:
            val = '0'
        out.write('   ' + o + ' = ' + val + '\n')
        print('  ', o, '=', val)
    out.write('\n')
    print('')

out.close()
