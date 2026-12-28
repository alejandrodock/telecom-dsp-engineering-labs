clc;clear;
t=0:0.1:10;
G=tf([0.15 1 25/14],[1 0])
H=zpk([],[-1/0.10522 -1/0.02952],0.98189)
GH=feedback(G,H)
step(G)
grid on