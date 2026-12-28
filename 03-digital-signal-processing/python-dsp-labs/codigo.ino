// DETECCION DE ALTURA CON INFRARROJO
// BRAZO Y LA BANDA CONTROLADOS POR BLUETOOTH(regocerCaja, moverIzq)

// IMPLEMENTACION DE BRAZO ARTICULADO CONTROLADO POR BLUETOOTH USANDO ARDUINO
// IMP. DE SISTEMA DE BANDA TRANSPORTADORA DE CAJAS CON BRAZO ARTICULADO POR BLUETOOTH USANDO ARDUINO
/*
PLATAFORMAS PARA DIAGRAMACION
TINKERCAD
WOKWI(ONLINE)
PROTEUS(PROBLEMAS DE VERSIONAMIENTO  8.9 /  8.8)
*/ 

/* 
BRAZO 
BLUETOTH
BANDA TRANSPORTADORA
2 SERVOMOTORES  DE ENGRANE METALICO COLOR NEGRO
*/

#include <Servo.h>//llamada a la libreria 

Servo base;      // Base del brazo
Servo servoIzq;  // Servo izquierdo (pin 5)
Servo servoDer;  // Servo derecho (pin 6)
Servo pinza;     // Pinza del brazo

//pines de servomotores
const int pinBase = 3;
const int pinServoIzq = 5;
const int pinServoDer = 6;
const int pinPinza = 10;
const int bandaT = 4;




// Funciones para las posiciones predefinidas
void posicionDeFrente() {
    //movimiento suave
  for (int pos = base.read(); pos <= 90; pos++) {
    base.write(30);
    delay(15);//espera de 15 ms
  }
  
  for (int pos = base.read(); pos >= 90; pos--) {
    base.write(pos);
    delay(15);
  }
  servoIzq.write(30);
  servoDer.write(30); // Inverso para simetría
  pinza.write(180);        // Pinza abierta
  delay(2000);
}

void posicionDeIzq() {
  for (int pos = base.read(); pos >= 10; pos--) {
    base.write(pos);
    delay(15);
  }
  for (int pos = base.read(); pos <= 10; pos++) {
    base.write(pos);
    delay(15);
  }
  servoIzq.write(30);
  servoDer.write(30); // Inverso para simetría
  pinza.write(180);        // Pinza abierta
  delay(2000);
}

void posicionDeDer() {
  for (int pos = base.read(); pos <= 170; pos++) {
    base.write(pos);
    delay(15);
  }
  for (int pos = base.read(); pos >= 170; pos--) {
    base.write(pos);
    delay(15);
  }
  servoIzq.write(30);
  servoDer.write(30); // Inverso para simetría
  pinza.write(180);        // Pinza abierta
  delay(2000);
}
void abrirPinza() {
  for (int pos = 180; pos >= 0; pos--) {
    pinza.write(pos);
    delay(15);
  }
  delay(1000);
}
void cerrarPinza() {
  for (int pos = 0; pos <= 180; pos++) {
    pinza.write(pos);
    delay(15);
  }
  delay(1000);
}

void setup() {
  base.attach(pinBase);
  servoIzq.attach(pinServoIzq);
  servoDer.attach(pinServoDer);
  pinza.attach(pinPinza);
  // Posición inicial: deFrente
  posicionDeFrente();
}
void loop() {
  // 1. Ir a posición deFrente (ya está en setup, pero lo repetimos para el bucle)
  posicionDeFrente();

  // 2. Cerrar la pinza para agarrar el objeto
  cerrarPinza();
  // 3. Llevar el brazo a posición deDer
  posicionDeDer();
  // 4. Abrir la pinza para soltar el objeto
  abrirPinza();
  // 5. Volver a posición deFrente
  posicionDeFrente();
  delay(5000); // Pausa antes de repetir
}
