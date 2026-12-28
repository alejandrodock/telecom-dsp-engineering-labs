pkg load control;
Ns = [1 4 20];
Ds = [1 8 20 10];
Ts = tf(Ns,Ds)
figure
rlocus(Ts);
legend('hide');
axis([-4 0 -4.5 4.5]);
[p,z] = pzmap(Ts);
p
z