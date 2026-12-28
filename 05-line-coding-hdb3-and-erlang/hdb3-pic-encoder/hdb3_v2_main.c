/*
 * Fichero: HDB3_Encoder_PIC16F628A_Corregido.c
 * Autor: Ivan Mendoza (Lógica Corregida)
 * Taller de Codificación HDB3
 *
 * Descripción:
 * Implementa un codificador HDB3 funcional.
 * La lógica de decisión B00V/000V se divide entre el 1er y 4to cero
 * para asegurar la salida correcta en tiempo real.
 *
 * Entrada: Trama serial NRZ en RB1 (Datos), sincronizada con reloj en RB0/INT (1 kHz).
 * Salida: Señales de control HDB3 (RA0, RA1) para un driver L293D.
 * Monitor: La entrada NRZ se refleja en RA2 para visualización en osciloscopio.
 */

#include <xc.h>

// --- Bits de Configuración ---
#pragma config FOSC = INTOSCIO  // Oscilador Interno, RA6/RA7 como I/O
#pragma config WDTE = OFF       // Watchdog Timer deshabilitado
#pragma config PWRTE = OFF      // Power-up Timer deshabilitado
#pragma config MCLRE = ON       // Pin MCLR habilitado
#pragma config BOREN = OFF      // Brown-out Detect deshabilitado
#pragma config LVP = OFF        // Low Voltage Programming deshabilitado
#pragma config CPD = OFF        // Protección de datos EEPROM deshabilitada
#pragma config CP = OFF         // Protección de código deshabilitada

#define _XTAL_FREQ 4000000 // Frecuencia del oscilador interno (4 MHz)

// --- Definiciones de Pines ---
#define HDB3_POS_PIN      PORTAbits.RA0 // Pin RA0
#define HDB3_NEG_PIN      PORTAbits.RA1 // Pin RA1
#define NRZ_MONITOR_OUT   PORTAbits.RA2 // Pin RA2
#define NRZ_DATA_IN       PORTBbits.RB1

// --- Variables Globales de la FSM (volatile por uso en ISR) ---
volatile int last_polarity = -1; // Polaridad del último '1' o 'B'. Inicia en -1 (+1 Pos, -1 Neg).
volatile int zero_count = 0;     // Contador de ceros consecutivos.
volatile int last_v_polarity = 1; // Polaridad de la última violación 'V' (inicia opuesta).

/*
 * Macro para enviar un pulso (simplifica la ISR)
 * p = 1 para Positivo, -1 para Negativo, 0 para Cero
 */
#define ENVIAR_PULSO(p) \
    if (p == 1) { \
        HDB3_POS_PIN = 1; HDB3_NEG_PIN = 0; \
    } else if (p == -1) { \
        HDB3_POS_PIN = 0; HDB3_NEG_PIN = 1; \
    } else { \
        HDB3_POS_PIN = 0; HDB3_NEG_PIN = 0; \
    }

/*
 * Rutina de Servicio de Interrupción (ISR)
 * Se dispara en cada flanco de subida del reloj de 1 kHz en RB0/INT
 * Lógica HDB3 corregida, con decisión dividida.
 */
void __interrupt() isr(void)
{
    if (INTCONbits.INTF) // Verificar si es la interrupción externa
    {
        // 1. Leer el bit NRZ y reflejarlo
        char nrz_bit = NRZ_DATA_IN;
        NRZ_MONITOR_OUT = nrz_bit;

        // 2. Lógica HDB3
        if (nrz_bit)
        {
            // --- Caso 1: Entrada es '1' ---
            // Se rompe cualquier racha de ceros.
            zero_count = 0;
            
            // Invertir polaridad (AMI)
            last_polarity = -last_polarity;
            
            // Generar pulso AMI
            ENVIAR_PULSO(last_polarity);
        }
        else
        {
            // --- Caso 2: Entrada es '0' ---
            zero_count++;

            // Determinar la polaridad necesaria para la *próxima* violación
            // (debe ser opuesta a la última violación)
            int v_needed_polarity = -last_v_polarity;

            // Determinar si la regla 000V cumple con la alternancia
            // (En 000V, 'V' toma la polaridad de 'last_polarity')
            if (last_polarity == v_needed_polarity)
            {
                // --- CASO 000V ---
                // (La polaridad del último '1' alterna con la última 'V')
                // La sustitución será 0 0 0 V

                if (zero_count == 4)
                {
                    // Es el 4to cero: Enviar 'V'
                    ENVIAR_PULSO(v_needed_polarity);
                    last_v_polarity = v_needed_polarity; // Actualizar última violación
                    // last_polarity NO cambia
                    zero_count = 0; // Reiniciar racha
                }
                else
                {
                    // Es el 1er, 2do o 3er cero: Enviar '0'
                    ENVIAR_PULSO(0);
                }
            }
            else
            {
                // --- CASO B00V ---
                // (La polaridad del último '1' NO alterna con la última 'V')
                // La sustitución será B 0 0 V
                // 'B' y 'V' tendrán la polaridad 'v_needed_polarity'

                if (zero_count == 1)
                {
                    // Es el 1er cero: Enviar 'B' AHORA
                    ENVIAR_PULSO(v_needed_polarity);
                    last_polarity = v_needed_polarity; // 'B' actualiza la polaridad AMI
                    last_v_polarity = v_needed_polarity; // 'B' cuenta como la última violación
                }
                else if (zero_count == 4)
                {
                    // Es el 4to cero: Enviar 'V'
                    ENVIAR_PULSO(v_needed_polarity);
                    // last_polarity NO cambia (ya lo actualizó 'B')
                    last_v_polarity = v_needed_polarity; // 'V' actualiza la última violación
                    zero_count = 0; // Reiniciar racha
                }
                else
                {
                    // Es el 2do o 3er cero: Enviar '0'
                    ENVIAR_PULSO(0);
                }
            }
        }

        // 3. Limpiar bandera de interrupción
        INTCONbits.INTF = 0; 
    }
}

/*
 * Función Principal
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
    OPTION_REGbits.INTEDG = 1; // Flanco de subida
    INTCONbits.INTE = 1;       // Habilitar INT
    INTCONbits.GIE = 1;        // Habilitar interrupciones globales

    // --- Bucle Infinito ---
    while(1)
    {
        // Modo idle, esperando interrupciones
    }
}