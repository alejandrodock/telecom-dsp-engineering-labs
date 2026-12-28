% SCRIPT COMPLETO PARA LQR AIRCRAFT

% Limpiar espacio de trabajo
clc;
clear;
close all;

% --- Paso 1: Definir Parámetros y Matrices ---
disp('--- Paso 1: Definiendo Parámetros y Matrices ---');

% Parámetros del sistema (de image_9be1fe.png)
m = 4;        % kg
J = 0.0475;   % kg m^2
r = 0.25;     % m
g = 9.8;      % m/s^2
c = 0.05;     % N s/m

% Matriz A (de image_9c3381.jpg)
A = [0 0 0 1 0 0;
     0 0 0 0 1 0;
     0 0 0 0 0 1;
     0 0 -g -c/m 0 0;
     0 0 0 0 -c/m 0;
     0 0 0 0 0 0];

% Matriz B (de image_9c3381.jpg)
B = [0 0;
     0 0;
     0 0;
     1/m 0;
     0 1/m;
     r/J 0];

% Matriz de ponderación de estados Q (Q_xi = I)
Q = eye(6);

disp('Matrices A, B y Q definidas.');
fprintf('\n\n');

% --- Paso 2: Caso 1 (rho = 10) ---
disp('--- Caso 1: rho = 10 ---');
rho_1 = 10;
R_1 = [rho_1 0; 0 rho_1]; % R = diag(rho, rho)
[K1, P1, E1] = lqr(A, B, Q, R_1);

disp('R_1 (Matriz de ponderación de entrada) =');
disp(R_1);
disp('K1 (Matriz de Ganancia) =');
disp(K1);
disp('P1 (Solución Ecuación de Riccati) =');
disp(P1);
disp('E1 (Polos de lazo cerrado) =');
disp(E1);
fprintf('\n\n');

% --- Paso 3: Caso 2 (rho = 10^4) ---
disp('--- Caso 2: rho = 10000 ---');
rho_2 = 10^4;
R_2 = [rho_2 0; 0 rho_2];
[K2, P2, E2] = lqr(A, B, Q, R_2);

disp('R_2 =');
disp(R_2);
disp('K2 (Matriz de Ganancia) =');
disp(K2);
disp('P2 (Solución Ecuación de Riccati) =');
disp(P2);
disp('E2 (Polos de lazo cerrado) =');
disp(E2);
fprintf('\n\n');

% --- Paso 4: Caso 3 (rho = 10^6) ---
disp('--- Caso 3: rho = 1000000 ---');
rho_3 = 10^6;
R_3 = [rho_3 0; 0 rho_3];
[K3, P3, E3] = lqr(A, B, Q, R_3);

disp('R_3 =');
disp(R_3);
disp('K3 (Matriz de Ganancia) =');
disp(K3);
disp('P3 (Solución Ecuación de Riccati) =');
disp(P3);
disp('E3 (Polos de lazo cerrado) =');
disp(E3);