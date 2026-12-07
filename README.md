# EE677 – Logic Simulator

A Python-based gate-level combinational logic simulator 

## Overview

The simulator reads a gate-level Verilog netlist, constructs the circuit representation, assigns logic levels to gates and evaluates the circuit for given input vectors.

## Features

- Gate-level Verilog netlist parsing
- Automatic circuit levelization
- Level-based gate evaluation
- Support for AND, OR, NOT, BUF, NAND, NOR, XOR and XNOR gates
- Multi-input gate support
- Combinational loop detection

## Levelization

- Primary inputs are assigned Level 0.
- Each gate is assigned a level based on its input signal levels.
- Gates are evaluated in increasing order of logic levels.
- Levelization ensures that input signals are available before a gate is evaluated.

## Test Circuit

**1-bit ALU**

- Inputs: A, B, Sel
- Output: OUT
- Operations: AND and XOR
- Selection implemented using a 2:1 multiplexer.

## Project Structure

| File | Description |
|---|---|
| `main.py` | Main simulation driver |
| `netlist_parser.py` | Verilog netlist parsing |
| `levels.py` | Gate levelization |
| `simulator.py` | Logic gate evaluation |
| `alu_netlist.v` | 1-bit ALU netlist |
| `input_vectors.txt` | Test input vectors |
| `output.txt` | Simulation output |

## Technologies

- Python 3
- Gate-level Verilog
- Combinational Logic
- Logic Simulation
- VLSI CAD
