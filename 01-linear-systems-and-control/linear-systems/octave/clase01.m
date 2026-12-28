% Guido Rodrigo Chambi Coaquira
% 25 de Agosto de 2021
% ----------------------------------------
% Antes de correr cargar 
% pkg load control
% ----------------------------------------
% Vi -----R1-----+-----R2-----+----Vo
%                |            |
%                R2           c
%                |            |
%                =            =
% ----------------------------------------

R1=1;R2=1;R3=1;C=2;
G1=tf(1,R1);
G2=tf(R2,1);
G3=tf(1,R3);
G4=tf(1,[C 0]);
G1.InputName='V1';G1.OutputName='I1';
G2.InputName='I2';G2.OutputName='V2';
G3.InputName='V3';G3.OutputName='I3';
G4.InputName='I3';G4.OutputName='Vo';
Sum1=sumblk('V1=Vi-V2');
Sum2=sumblk('I2=I1-I3');
Sum3=sumblk('V3=V2-Vo');
Ts = connect(G1,G2,G3,G4,Sum1,Sum2,Sum3,'Vi','Vo');
tf(Ts)