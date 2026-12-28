/*
 HDB3_Encoder_PIC16F628A_Final_RZ.c
 Autores: Ivan Mendoza, Josue Sanchez, Marcell Mercado
 Descripción: Codificador HDB3 RZ (Return-to-Zero) síncrono.
 */


#include <xc.h>

// --- Bits de Configuración (Sin Cambios) ---
#pragma config FOSC = INTOSCIO  // Oscilador Interno, RA6/RA7 como I/O
#pragma config WDTE = OFF       // Watchdog Timer deshabilitado
#pragma config PWRTE = OFF      // Power-up Timer deshabilitado
#pragma config MCLRE = ON       // Pin MCLR habilitado
#pragma config BOREN = OFF      // Brown-out Detect deshabilitado
#pragma config LVP = OFF        // Low Voltage Programming deshabilitado
#pragma config CPD = OFF        // Protección de datos EEPROM deshabilitada
#pragma config CP = OFF         // Protección de código deshabilitada

// Frecuencia de 4MHz
#define _XTAL_FREQ 4000000 

// --- Definiciones de Pines (Sin Cambios) ---
#define HDB3_POS_PIN      PORTAbits.RA0 // Pin RA0
#define HDB3_NEG_PIN      PORTAbits.RA1 // Pin RA1
#define NRZ_MONITOR_OUT   PORTAbits.RA2 // Pin RA2
#define NRZ_DATA_IN       PORTBbits.RB1

// --- Variables Globales de la FSM (volatile por uso en ISR) ---
volatile int last_polarity = -1; // Polaridad del último '1'. Inicia en -1.
volatile int zero_count = 0;     // Contador de ceros consecutivos.
volatile int bit_count = 0;      // Contador de bits para trama de 8 bits

/*
 * Rutina de Servicio de Interrupción (ISR)
 * Se dispara en AMBOS flancos del reloj (subida y bajada)
 */
void __interrupt() isr(void)
{
    if (INTCONbits.INTF) // Verificar si es la interrupción externa
    {
        // --- INICIO DE MODIFICACION FINAL (Lógica RZ por Flancos) ---
        
        // Comprobar si estamos en el FLANCO DE SUBIDA
        // (INTEDG = 1 significa que la interrupción SUCEDIÓ en subida)
        if (OPTION_REGbits.INTEDG == 1)
        {
            // --- A. FLANCO DE SUBIDA: Calcular y mostrar pulso ---

            // 1. Leer el bit NRZ y reflejarlo
            char nrz_bit = NRZ_DATA_IN;
            NRZ_MONITOR_OUT = nrz_bit;

            // 2. Implementación de la FSM HDB3
            if (nrz_bit)
            {
                // --- Caso 1: Entrada es '1' ---
                zero_count = 0;
                last_polarity = -last_polarity; // Invertir polaridad (AMI)
                
                if (last_polarity == 1) {
                    HDB3_POS_PIN = 1; HDB3_NEG_PIN = 0;
                } else {
                    HDB3_POS_PIN = 0; HDB3_NEG_PIN = 1;
                }
            }
            else
            {
                // --- Caso 2: Entrada es '0' ---
                zero_count++;
                
                if (zero_count == 4)
                {
                    // --- Caso especial '000+' ---
                    HDB3_POS_PIN = 1;
                    HDB3_NEG_PIN = 0;
                    zero_count = 0;
                }
                else
                {
                    // Cero normal (0V)
                    HDB3_POS_PIN = 0;
                    HDB3_NEG_PIN = 0;
                }
            }

            // 3. Lógica de Reset de 8 bits
            bit_count++;
            if (bit_count >= 8)
            {
                bit_count = 0;
                last_polarity = -1;
                zero_count = 0;
            }
            
            // 4. CAMBIAR INTERRUPCIÓN: Esperar flanco de BAJADA
            OPTION_REGbits.INTEDG = 0;
        }
        else // (Si INTEDG == 0)
        {
            // --- B. FLANCO DE BAJADA: Forzar "Return-to-Zero" ---
            
            // La única tarea es poner la salida a 0V.
            HDB3_POS_PIN = 0;
            HDB3_NEG_PIN = 0;
            
            // 2. CAMBIAR INTERRUPCIÓN: Esperar flanco de SUBIDA
            OPTION_REGbits.INTEDG = 1;
        }
        
        // --- FIN DE MODIFICACION FINAL ---

        // 5. Limpiar bandera de interrupción (SIEMPRE AL FINAL)
        INTCONbits.INTF = 0; 
    }
}

/*
 * Función Principal (Sin Cambios)
 */
void main(void) 
{
    // --- Inicialización del Sistema ---
    
    // Deshabilitar comparadores
    CMCON = 0x07;
    
    // Configurar pines de PUERTO A (RA0, RA1, RA2) como SALIDA
    TRISA = 0b11111000;
    PORTA = 0x00; // Iniciar salidas en 0
    
    // Configurar pines de PUERTO B
    TRISB = 0b00000011; // RB0 (INT) y RB1 (Datos) como ENTRADA
    
    // Configurar Interrupción Externa (RB0/INT)
    // --- INICIA en flanco de subida ---
    OPTION_REGbits.INTEDG = 1; 
    INTCONbits.INTE = 1;       // Habilitar INT
    INTCONbits.GIE = 1;        // Habilitar interrupciones globales

    // --- Bucle Infinito ---
    while(1)
    {
        // Modo idle, esperando interrupciones
    }
}