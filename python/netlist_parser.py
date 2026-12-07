# parses gate level verilog netlist (only primitive gates, not full verilog)
import re

gate_types = ['and','or','not','nand','nor','xor','xnor','buf']

def parse_verilog(filename):
    f = open(filename)
    text = f.read()
    f.close()

    text = re.sub(r'//.*', '', text)  # will remove comments

    inputs = []
    for grp in re.findall(r'input\s+([^;]+);', text):
        for s in grp.split(','):
            inputs.append(s.strip())

    outputs = []
    for grp in re.findall(r'output\s+([^;]+);', text):
        for s in grp.split(','):
            outputs.append(s.strip())

    gates = {}
    gate_options = ''
    for gt in gate_types:
        if gate_options == '':
            gate_options = gt
        else:
            gate_options = gate_options + '|' + gt
    pat = r'(' + gate_options + r')\s+\w+\s*\(([^)]+)\)\s*;'
    matches = re.findall(pat, text)

    for match in matches:
        gtype = match[0]
        sig = match[1]
        sig_list = []
        for s in sig.split(','):
            sig_list.append(s.strip())
        out_sig = sig_list[0]
        in_sigs = sig_list[1:]
        gates[out_sig] = (gtype.upper(), in_sigs)

    return inputs, outputs, gates

