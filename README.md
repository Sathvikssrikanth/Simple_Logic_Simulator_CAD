# Logic Simulator – Gate-Level Verilog Simulation

A Python-based combinational logic simulator that reads a gate-level Verilog netlist, extracts the circuit structure, levelizes the gates, and simulates the circuit in level order.

**Course:** EE677 – Foundation of VLSI CAD  
**Assignment:** Assignment 1 – Logic Simulator  
**Language:** Python 3

---

## Overview

The objective of this assignment is to develop a logic simulator capable of:

- Reading a gate-level Verilog netlist.
- Identifying primary inputs, primary outputs, and gate instantiations.
- Constructing an internal representation of the circuit.
- Assigning logic levels to the gates.
- Evaluating gates in level order for a given set of input vectors.
- Reporting the resulting logic values at the primary outputs.

The simulator is designed to work with different combinational circuits without hardcoding signal names or gate counts.

## Simulator Architecture

The simulation flow consists of four major stages:

1. **Netlist Parsing:** Extracts primary inputs, outputs, and primitive gate instantiations from the Verilog netlist.
2. **Levelization:** Assigns a logic level to every gate based on the levels of its input signals.
3. **Logic Simulation:** Evaluates gates in the generated level order.
4. **Output Generation:** Reports the primary output values for every input vector, both on the terminal and in an output file.

### Levelization Algorithm

All primary inputs are assigned level 0.

The level of each gate is calculated using:

\[
L(g)=1+\max_{i\in Inputs(g)} L(i)
\]

A gate is assigned a level only when all its input signals have already been assigned levels.

The resulting evaluation order ensures that every gate is evaluated only after its input values are available.

If no further gates can be levelized, the simulator reports a warning indicating a possible combinational loop.

## Supported Logic Gates

The simulator supports the following eight Verilog primitive gate types:

| Gate | Operation |
|---|---|
| AND | Logical AND |
| OR | Logical OR |
| NOT | Logical inversion |
| BUF | Buffer |
| NAND | NOT AND |
| NOR | NOT OR |
| XOR | Exclusive OR |
| XNOR | Exclusive NOR |

Multi-input gates are supported by the gate evaluation functions.

## Test Circuit – 1-Bit ALU

The simulator is tested using a 1-bit ALU that computes both AND and XOR operations and selects the required result using a select signal.

**Inputs:** A, B, Sel  
**Output:** OUT

The circuit implements:

\[
OUT =
\begin{cases}
A \land B & Sel=0\\
A \oplus B & Sel=1
\end{cases}
\]

The selection is implemented using primitive gates to construct a 2:1 multiplexer.

### Gate-Level Implementation

The ALU consists of:
- AND gate to compute the AND operation.
- XOR gate to compute the XOR operation.
- NOT gate to generate the complemented select signal.
- AND gates to implement the multiplexer paths.
- OR gate to combine the selected result.

### Simulation Results

All eight possible combinations of A, B, and Sel are tested.

| A | B | Sel | Expected OUT | Simulated OUT |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 |

The simulated outputs match the expected truth table for all eight input combinations.

## Project Structure

```text
.
├── Simulator Files & Run steps/
│   ├── alu_netlist.v
│   ├── input_vectors.txt
│   ├── levels.py
│   ├── main.py
│   ├── netlist_parser.py
│   ├── output.txt
│   ├── simulator.py
│   └── Steps_to_run.txt
│
└── 25M1175_Assign_01.pdf
```

### Module Description

| File | Description |
|---|---|
| `alu_netlist.v` | Gate-level Verilog description of the 1-bit ALU |
| `netlist_parser.py` | Parses primary inputs, outputs, and gate instantiations |
| `levels.py` | Assigns logic levels and generates gate evaluation order |
| `simulator.py` | Implements primitive gate evaluation and circuit simulation |
| `main.py` | Main driver connecting parsing, levelization, and simulation |
| `input_vectors.txt` | Contains input combinations for simulation |
| `output.txt` | Stores simulation results |

## How to Run

### Requirements

- Python 3.x
- No external Python libraries are required.

### Step 1: Navigate to the simulator directory

```bash
cd "Simulator Files & Run steps"
```

### Step 2: Specify input vectors

Edit `input_vectors.txt` to provide the desired input combinations.

Each line represents one input vector, with bits arranged in the order of primary inputs declared in the Verilog netlist.

For the given ALU:

```text
000
001
010
011
100
101
110
111
```

### Step 3: Run the simulator

```bash
python3 main.py
```

### Step 4: View the results

The simulation results are:
- Printed directly in the terminal.
- Saved in `output.txt`.

## Key Features

- Automatic extraction of circuit information from gate-level Verilog.
- Generic gate-level simulation without hardcoded signal names or gate counts.
- Level-based gate scheduling.
- Support for eight primitive logic gates.
- Multi-input gate evaluation.
- Detection of circuits that cannot be completely levelized, indicating a possible combinational loop.
- Simulation of multiple input vectors in a single execution.

## Conclusion

A combinational logic simulator was successfully developed using Python. It reads a gate-level Verilog netlist, constructs the circuit representation, assigns logic levels to the gates, and evaluates the circuit in level order.

The simulator was verified using a 1-bit ALU for all possible input combinations, and the simulated outputs matched the expected results.

