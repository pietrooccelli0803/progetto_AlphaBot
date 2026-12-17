import RPi.GPIO as GPIO


class AlphaBot:

    def __init__(self, speed=50):
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)

        # Pin motori
        self.IN1 = 12
        self.IN2 = 13
        self.IN3 = 20
        self.IN4 = 21

        self.EN_A = 6
        self.EN_B = 26

        GPIO.setup(self.IN1, GPIO.OUT)
        GPIO.setup(self.IN2, GPIO.OUT)
        GPIO.setup(self.IN3, GPIO.OUT)
        GPIO.setup(self.IN4, GPIO.OUT)

        GPIO.setup(self.EN_A, GPIO.OUT)
        GPIO.setup(self.EN_B, GPIO.OUT)

        # Sensori ostacoli
        self.DR = 16  # destro                    
        self.DL = 19  # sinistro                  
        GPIO.setup(self.DR, GPIO.IN, GPIO.PUD_UP)  
        GPIO.setup(self.DL, GPIO.IN, GPIO.PUD_UP)  

        self.direzione = None  # ricorda l'ultimo movimento 

        self.pwm_a = GPIO.PWM(self.EN_A, 1000)
        self.pwm_b = GPIO.PWM(self.EN_B, 1000)

        self._speed = max(0, min(100, speed))
        self.pwm_a.start(self._speed)
        self.pwm_b.start(self._speed)

        self.stop()

    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value):
        self._speed = max(0, min(100, value))
        self.pwm_a.ChangeDutyCycle(self._speed)
        self.pwm_b.ChangeDutyCycle(self._speed)

    def increase_speed(self, step=10):
        self.speed = self._speed + step

    def decrease_speed(self, step=10):
        self.speed = self._speed - step

    def backward(self):
        self.direzione = "backward"
        GPIO.output(self.IN1, GPIO.LOW)
        GPIO.output(self.IN2, GPIO.HIGH)
        GPIO.output(self.IN3, GPIO.HIGH)
        GPIO.output(self.IN4, GPIO.LOW)

    def forward(self):
        self.direzione = "forward"
        GPIO.output(self.IN1, GPIO.HIGH)
        GPIO.output(self.IN2, GPIO.LOW)
        GPIO.output(self.IN3, GPIO.LOW)
        GPIO.output(self.IN4, GPIO.HIGH)

    def right(self):
        self.direzione = "right"
        GPIO.output(self.IN1, GPIO.HIGH)
        GPIO.output(self.IN2, GPIO.LOW)
        GPIO.output(self.IN3, GPIO.HIGH)
        GPIO.output(self.IN4, GPIO.LOW)

    def left(self):
        self.direzione = "left"
        GPIO.output(self.IN1, GPIO.LOW)
        GPIO.output(self.IN2, GPIO.HIGH)
        GPIO.output(self.IN3, GPIO.LOW)
        GPIO.output(self.IN4, GPIO.HIGH)

    def stop(self):
        self.direzione = None
        GPIO.output(self.IN1, GPIO.LOW)
        GPIO.output(self.IN2, GPIO.LOW)
        GPIO.output(self.IN3, GPIO.LOW)
        GPIO.output(self.IN4, GPIO.LOW)

    def ostacolo(self): # Sensori destro e sinistro
        return GPIO.input(self.DR) == 0 or GPIO.input(self.DL) == 0

    def cleanup(self):
        self.stop()
        self.pwm_a.stop()
        self.pwm_b.stop()
        GPIO.cleanup()