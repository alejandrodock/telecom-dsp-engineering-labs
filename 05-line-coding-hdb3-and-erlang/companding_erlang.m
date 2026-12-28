%% SIMULACIÓN DE LEY DE COMPRESIÓN Y EXPANSIÓN
function compresion_expansion()
    % Configuración básica
    clear all; close all; clc;
    
    % Parámetros de simulación
    Fs = 8000;               % Frecuencia de muestreo (Hz)
    t = 0:1/Fs:1;            % Vector de tiempo
    f1 = 100;                % Frecuencia 1 (Hz)
    mu = 255;                % Parámetro mu-law
    A = 87.6;                % Parámetro A-law
    bits = 8;                % Bits de cuantificación
    
    % Generación de señal de prueba
    x_sin = 0.8 * sin(2*pi*f1*t);
    
    % Funciones de compresión/expansión
    mu_compress = @(x, mu) sign(x) .* log(1 + mu*abs(x)) / log(1 + mu);
    mu_expand = @(y, mu) sign(y) .* ((1+mu).^abs(y) - 1) / mu;
    
    A_compress = @(x, A) (abs(x) < 1/A) .* (A*abs(x)/(1+log(A))) .* sign(x) + ...
                         (abs(x) >= 1/A) .* ((1+log(A*abs(x)))/(1+log(A))) .* sign(x);
    
    A_expand = @(y, A) (abs(y) < 1/(1+log(A))) .* (abs(y)*(1+log(A))/A) .* sign(y) + ...
                       (abs(y) >= 1/(1+log(A))) .* (exp(abs(y)*(1+log(A))-1)/A) .* sign(y);
    
    % Aplicación de compresión
    y_mu = mu_compress(x_sin, mu);
    y_A = A_compress(x_sin, A);
    
    % Expansión (recuperación)
    x_rec_mu = mu_expand(y_mu, mu);
    x_rec_A = A_expand(y_A, A);
    
    % Cálculo de métricas
    mse_mu = mean((x_sin - x_rec_mu).^2);
    mse_A = mean((x_sin - x_rec_A).^2);
    
    snr_mu = 10*log10(mean(x_sin.^2)/mse_mu);
    snr_A = 10*log10(mean(x_sin.^2)/mse_A);
    
    % Visualización de resultados
    figure('Position', [100, 100, 1200, 500]);
    
    subplot(1,2,1);
    plot(t(1:200), x_sin(1:200), 'b-', 'LineWidth', 1.5);
    hold on;
    plot(t(1:200), x_rec_mu(1:200), 'r--', 'LineWidth', 1.5);
    title('Comparación: Original vs μ-law');
    xlabel('Tiempo (s)'); ylabel('Amplitud');
    legend('Original', 'Recuperada μ-law');
    grid on;
    
    subplot(1,2,2);
    plot(t(1:200), x_sin(1:200), 'b-', 'LineWidth', 1.5);
    hold on;
    plot(t(1:200), x_rec_A(1:200), 'g--', 'LineWidth', 1.5);
    title('Comparación: Original vs A-law');
    xlabel('Tiempo (s)'); ylabel('Amplitud');
    legend('Original', 'Recuperada A-law');
    grid on;
    
    % Resultados en consola
    fprintf('\n=== RESULTADOS DE SIMULACIÓN ===\n');
    fprintf('MSE μ-law: %.6f\n', mse_mu);
    fprintf('MSE A-law: %.6f\n', mse_A);
    fprintf('SNR μ-law: %.2f dB\n', snr_mu);
    fprintf('SNR A-law: %.2f dB\n', snr_A);
    fprintf('Mejora μ-law vs A-law: %.2f dB\n', snr_A - snr_mu);
end

function analisis_espectral(senal, Fs, nombre)
    % Análisis espectral de una señal
    N = length(senal);
    f = Fs*(0:(N/2))/N;
    
    % Transformada de Fourier
    Y = fft(senal);
    P2 = abs(Y/N);
    P1 = P2(1:N/2+1);
    P1(2:end-1) = 2*P1(2:end-1);
    
    % Gráfico
    figure;
    plot(f, 20*log10(P1), 'b', 'LineWidth', 1.5);
    title(['Espectro de ' nombre]);
    xlabel('Frecuencia (Hz)');
    ylabel('Magnitud (dB)');
    grid on;
    xlim([0 2000]);
end

function [mse, snr] = calcular_metricas(original, recuperada)
    % Cálculo de MSE y SNR
    mse = mean((original - recuperada).^2);
    potencia_senal = mean(original.^2);
    snr = 10*log10(potencia_senal/mse);
end