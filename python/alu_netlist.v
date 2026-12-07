// 1-bit ALU: out = A op B, where op selected by S
// S=0 does AND, S=1 does XOR  (Sel picks which result reaches OUT)
module alu1bit(A, B, Sel, OUT);
    input A, B, Sel;
    output OUT;
    wire R0, R1, NSel, M0, M1;

    and G1 (R0, A, B);      // AND result
    xor G2 (R1, A, B);      // XOR result
    not G3 (NSel, Sel);
    and G4 (M0, R0, NSel);  // mux 0
    and G5 (M1, R1, Sel);   // mux 1
    or  G6 (OUT, M0, M1);
endmodule
