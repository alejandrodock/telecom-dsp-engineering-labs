clear
clc
syms s
R1=1;
R2=1;
R3=1;
C1=1;
C2=1;
C3=1;
z=(R2*R3*C3*s+R3)/(C3*s*(R2+R3)+1)
a=(R1+z+1/(C2*s))/(R1*C1*s)+1/(C2*s)
v=a/(a+z)
V=simplify(v)
A=strcat('$$','X(\omega) = ',char(latex(V)),'$$');
text('Interpreter','latex','String',A,'Position',[0 .5],'FontSize',14)
