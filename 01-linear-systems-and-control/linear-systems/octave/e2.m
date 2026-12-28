% Primero cargar el package control para utilizar sumblk
% pkg load control
%
R1=1;R2=1;R1=1;C1=1;C2=1;C3=1;R=1;
G1=tf(1,R1);
G2=tf(1,R2);
G3=tf(1,R3);
G4=tf(1,[C1 0]);
G5=tf(1,[C2 0]);
G6=tf(1,[C3 0]);
G7=tf(1,R);
G1.InputName = 'V1';G1.OutputName = 'I1';
G2.InputName = 'V2';G2.OutputName = 'I2';
G3.InputName = 'V3';G3.OutputName = 'I3';
G4.InputName = 'I4';G4.OutputName = 'V4';
G5.InputName = 'I5';G5.OutputName = 'V5';
G6.InputName = 'I6';G6.OutputName = 'Vo';
G7.InputName = 'V6';G7.OutputName = 'I7';
Sum1 = sumblk('V1 = Vi - V4');
Sum2 = sumblk('I4 = I1 - I2 - I7');
Sum3 = sumblk('V2 = V4 - V5');
Sum4 = sumblk('I5 = I2 - I3');
Sum5 = sumblk('V3 = V5 - Vo');
Sum6 = sumblk('I6 = I3 + I7');
Sum7 = sumblk('V6 = V2 + V3');
Ts = connect(G1,G2,G3,G4,G5,G6,G7,Sum1,Sum2,Sum3,Sum4,Sum5,Sum6,Sum7,'Vi','Vo');
tf(Ts)
