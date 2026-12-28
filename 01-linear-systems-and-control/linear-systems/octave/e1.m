% Primero cargar el package control para utilizar sumblk
% pkg load control
%
R1=1;R2=1;R3=1;C1=1;C2=1;C3=1;
G1=tf(1,R1);
G2=tf(1,R2);
G3=tf(1,R3);
G4=tf(1,[C1 0]);
G5=tf(1,[C2 0]);
G6=tf(1,[C3 0]);
G1.InputName = 'V2';G1.OutputName = 'I1';
G2.InputName = 'V3';G2.OutputName = 'I4';
G3.InputName = 'V5';G3.OutputName = 'I5';
G4.InputName = 'I3';G4.OutputName = 'V1';
G5.InputName = 'I2';G5.OutputName = 'V6';
G6.InputName = 'I5';G6.OutputName = 'V4';
Sum1 = sumblk('V2 = Vi - V1');
Sum2 = sumblk('V3 = Vi - Vo');
Sum3 = sumblk('V5 = V3 - V4');
Sum4 = sumblk('I2 = I4 + I5');
Sum5 = sumblk('I3 = I1 + I2');
Sum6 = sumblk('Vo = V1 + V6');
Ts = connect(G1,G2,G3,G4,G5,G6,Sum1,Sum2,Sum3,Sum4,Sum5,Sum6,'Vi','Vo');
tf(Ts)
