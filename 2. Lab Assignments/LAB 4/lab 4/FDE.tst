load CPU.hdl,
output-file FDE.out,
output-list time%S1.4.1 instruction%B0.16.0 outM%D1.6.1 writeM%B3.1.3 addressM%D1.5.1 pc%D0.5.0 ARegister[]%D1.6.1 DRegister[]%D1.6.1;

set reset 0,
set inM 0,
output;

set instruction %B0000000000010100,
tick, output, tock, output;

set instruction %B1110110000010000,
tick, output, tock, output;

set instruction %B1110001111001000,
tick, output, tock, output;