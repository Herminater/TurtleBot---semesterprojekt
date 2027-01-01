Denne fil er AI-genereret

# Autonom TurtleBot

Semesterprojekt i computerteknologi på Aarhus Universitet. Robotten kører selv rundt i et ukendt miljø, undgår forhindringer og registrerer farvede markeringer ("victims") undervejs.

## Sådan virker det

- **Navigation:** LiDAR-målinger deles op i front, venstre og højre. Robotten drejer mod den side, hvor der er mest plads, og sænker farten, når noget er tæt på.
- **Sikkerhed:** Er noget så tæt på, at LiDAR'en ikke kan måle det, bakker eller drejer robotten væk.
- **Udforskning:** Hvert 15. sekund drejer den i en tilfældig retning.
- **Markeringer:** En RGB-sensor måler farver. En markering tælles først med, når den er målt to gange i træk, og så lyser en LED.
- **Statistik:** Gennemsnitsfart, nærkontakter og fundne markeringer udskrives hvert sekund.

## Teknik

Python og ROS 2 (`rclpy`) på en Raspberry Pi. Robotten er en TurtleBot3 Burger med LiDAR, en RGB-sensor via I2C og en LED på GPIO 17.

## Kør programmet

Med robottens ROS 2-noder startet:

```
python3 runRobot.py
```

Al koden ligger i `runRobot.py`.


