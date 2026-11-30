// ================================
// Rubik's Cube Robot - 6 Motors
// Arduino + A4988
// ================================


// -------- Motor Pins --------

const byte STEP_U = 24;
const byte DIR_U  = 22; 

const byte STEP_F = 28;
const byte DIR_F  = 26;

const byte STEP_R = 32;
const byte DIR_R  = 30;

const byte STEP_D = 36;
const byte DIR_D  = 34;

const byte STEP_L = 40;
const byte DIR_L  = 38;

const byte STEP_B = 44;
const byte DIR_B  = 42;


// -------- Cube Settings --------

int STEPS90 = 50;

// Controlled by Python
int motorSpeed = 800;


// ================================
// Move Stepper
// ================================

void moveMotor(byte stepPin, byte dirPin, bool direction, int steps)
{
  digitalWrite(dirPin, direction);


  for(int i = 0; i < steps; i++)
  {
    digitalWrite(stepPin, HIGH);
    delayMicroseconds(motorSpeed);

    digitalWrite(stepPin, LOW);
    delayMicroseconds(motorSpeed);
  }
}


// ================================
// Face Moves
// Directions inverted from testing
// ================================


// Right
void moveR()
{
  moveMotor(STEP_R, DIR_R, LOW, STEPS90);
}

void moveRp()
{
  moveMotor(STEP_R, DIR_R, HIGH, STEPS90);
}

void moveR2()
{
  moveMotor(STEP_R, DIR_R, LOW, STEPS90*2);
}


// Left
void moveL()
{
  moveMotor(STEP_L, DIR_L, LOW, STEPS90);
}

void moveLp()
{
  moveMotor(STEP_L, DIR_L, HIGH, STEPS90);
}

void moveL2()
{
  moveMotor(STEP_L, DIR_L, LOW, STEPS90*2);
}


// Up
void moveU()
{
  moveMotor(STEP_U, DIR_U, LOW, STEPS90);
}

void moveUp()
{
  moveMotor(STEP_U, DIR_U, HIGH, STEPS90);
}

void moveU2()
{
  moveMotor(STEP_U, DIR_U, LOW, STEPS90*2);
}


// Down
void moveD()
{
  moveMotor(STEP_D, DIR_D, LOW, STEPS90);
}

void moveDp()
{
  moveMotor(STEP_D, DIR_D, HIGH, STEPS90);
}

void moveD2()
{
  moveMotor(STEP_D, DIR_D, LOW, STEPS90*2);
}


// Front
void moveF()
{
  moveMotor(STEP_F, DIR_F, LOW, STEPS90);
}

void moveFp()
{
  moveMotor(STEP_F, DIR_F, HIGH, STEPS90);
}

void moveF2()
{
  moveMotor(STEP_F, DIR_F, LOW, STEPS90*2);
}


// Back
void moveB()
{
  moveMotor(STEP_B, DIR_B, LOW, STEPS90);
}

void moveBp()
{
  moveMotor(STEP_B, DIR_B, HIGH, STEPS90);
}

void moveB2()
{
  moveMotor(STEP_B, DIR_B, LOW, STEPS90*2);
}



// ================================
// Setup
// ================================

void setup()
{

  pinMode(STEP_U,OUTPUT);
  pinMode(DIR_U,OUTPUT);

  pinMode(STEP_F,OUTPUT);
  pinMode(DIR_F,OUTPUT);

  pinMode(STEP_R,OUTPUT);
  pinMode(DIR_R,OUTPUT);

  pinMode(STEP_D,OUTPUT);
  pinMode(DIR_D,OUTPUT);

  pinMode(STEP_L,OUTPUT);
  pinMode(DIR_L,OUTPUT);

  pinMode(STEP_B,OUTPUT);
  pinMode(DIR_B,OUTPUT);


  Serial.begin(115200);

  Serial.println("READY");
}



// ================================
// Serial Control
// ================================

void loop()
{

  if(Serial.available())
  {

    String cmd = Serial.readStringUntil('\n');

    cmd.trim();


    // -------- Speed --------

    if(cmd.startsWith("SPEED"))
    {

      motorSpeed = cmd.substring(6).toInt();

      Serial.print("Speed set to: ");
      Serial.println(motorSpeed);

      Serial.println("OK");

      return;
    }



    // -------- Moves --------


    if(cmd=="R")
      moveR();

    else if(cmd=="R'")
      moveRp();

    else if(cmd=="R2")
      moveR2();



    else if(cmd=="L")
      moveL();

    else if(cmd=="L'")
      moveLp();

    else if(cmd=="L2")
      moveL2();



    else if(cmd=="U")
      moveU();

    else if(cmd=="U'")
      moveUp();

    else if(cmd=="U2")
      moveU2();



    else if(cmd=="D")
      moveD();

    else if(cmd=="D'")
      moveDp();

    else if(cmd=="D2")
      moveD2();



    else if(cmd=="F")
      moveF();

    else if(cmd=="F'")
      moveFp();

    else if(cmd=="F2")
      moveF2();



    else if(cmd=="B")
      moveB();

    else if(cmd=="B'")
      moveBp();

    else if(cmd=="B2")
      moveB2();



    Serial.println("OK");

  }

}