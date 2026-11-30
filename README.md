# Rubik's Cube Solver Robot

A 3D-printed robot that turns a physical 3×3 cube one face at a time. Enter the sticker colors in the desktop app, generate a solution, and press **GO** to send the turns to an Arduino. Six stepper motors surround the cube, each aligned to turn one face.

![Robot turning the faces of a physical cube](media/robot-demo.gif)

[Watch the short hardware demo (MP4)](media/robot-demo.mp4)

## From stickers to motor steps

1. **Enter the cube state.** The Python app displays an editable cube net. It encodes the stickers in `URFDLB` face order and passes that state to the Kociemba two-phase solver.
2. **Queue the moves.** The app shows the solution before execution. It sends standard notation such as `R`, `U'`, and `F2` over USB serial at 115200 baud.
3. **Turn the cube.** The Arduino maps each token to a motor, direction, and step count. The firmware is configured for 50 pulses per quarter turn and replies with `OK` so the app can advance the queue.

The app also includes scramble and pattern controls, adjustable motor timing, and a solve timer.

## Mechanical design and electronics

The frame holds six motors around the cube and positions their couplers against the faces. The CAD assembly shows how the frame, motor mounts, and couplers fit together. The electronics photo shows the Arduino-compatible controller and A4988 stepper drivers on the prototype bench.

| CAD assembly | Motor mounts |
| --- | --- |
| ![CAD render showing the frame and motor layout](media/cad-assembly.jpg) | ![Printed frame and installed stepper motors](media/motor-mounts.jpg) |

![Controller and stepper drivers on the prototype bench](media/controller-and-drivers.jpg)

![Assembled robot holding a cube between the motor couplers](media/assembled-robot.jpg)

## Source and setup

- [Cubesolver.py](Cubesolver.py) contains the Tkinter interface, cube model, solution queue, and serial communication.
- [CubeRobotFull.ino](firmware/CubeRobotFull/CubeRobotFull.ino) contains the Arduino firmware and the step and direction pin assignments.

Install the Python dependencies in an environment with Tkinter, then start the desktop app.

```sh
python -m pip install -r requirements.txt
python Cubesolver.py
```

To use the physical robot, upload the sketch to the matching Arduino board and set `COM_PORT` near the top of `Cubesolver.py` to your board's serial port. The included pin assignments, turn directions, and step counts reflect this prototype. Check each face's travel and direction on your hardware before running a full move sequence.
