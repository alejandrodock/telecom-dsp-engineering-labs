clear
clc
n = -2:8;
x = [1,2,3,4,5,6,5,4,3,2,1];
n1 = n + 2;
n2 = 3 - n;

% Gráfica de x[n]
subplot(4,1,1);
stem(n, x, 'filled');
title('x[n]');
grid on;
axis([-5 11 -0.2 7]);

% Gráfica de x[3-n]
subplot(4,1,2);
stem(n2, x, 'filled');
title('x[3-n]');
grid on;
axis([-5 11 -0.2 7]);

% Gráfica de x[n-2]
subplot(4,1,3);
stem(n1, x, 'filled');
title('x[n-2]');
grid on;
axis([-5 11 -0.2 7]);

% Combinar n1 y n2 sin repetir valores
n_combined = union(n1, n2);

% Inicializar x_sum con ceros para n_combined
x_sum = zeros(size(n_combined));

% Sumar los valores correspondientes de x[3-n] y x[n-2] en n_combined
for i = 1:length(n_combined)
    idx_n2 = find(n2 == n_combined(i), 1);
    idx_n1 = find(n1 == n_combined(i), 1);
    
    if ~isempty(idx_n2)
        x_sum(i) = x_sum(i) + x(idx_n2);
    end
    if ~isempty(idx_n1)
        x_sum(i) = x_sum(i) + x(idx_n1);
    end
end

% Gráfica de la suma
subplot(4,1,4);
stem(n_combined, x_sum, 'filled');
title('Suma de x[3-n] y x[n-2]');
grid on;
axis([-5 11 -0.2 7]);





clear 
clc

n=-15:15;
x=zeros(size(n));
x(n>=10)=1;
xpar=0.5*(x + flip(x));
ximpar=0.5*(x - flip(x));

subplot(3,1,1);
stem(n, x, 'filled');
title('x[n]');
grid on;
axis([-15 15 -0.2 1.5]);

subplot(3,1,2);
stem(n, xpar, 'filled');
title('xpar[n]');
grid on;
axis([-15 15 -1 1]);

subplot(3,1,3);
stem(n, ximpar, 'filled');
title('ximpar[n]');
grid on;
axis([-15 15 -1 1]);