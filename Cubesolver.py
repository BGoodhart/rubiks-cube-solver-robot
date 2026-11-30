import tkinter as tk
import random
import serial
import time


# ==========================
# Robot Settings
# ==========================

# ==========================
# Robot Settings
# ==========================

COM_PORT = "COM3"

motorSpeed = 750       # Arduino step delay (lower = faster)
moveInterval = 150     # Delay between moves (ms)

pendingMoves = []

# ==========================
# Kociemba
# ==========================

try:
    import kociemba
except ImportError:
    kociemba = None



# ==========================
# Cube Settings
# ==========================

FACES = ["U", "R", "F", "D", "L", "B"]

COLORS = {
    "U": "white",
    "R": "red",
    "F": "green",
    "D": "yellow",
    "L": "orange",
    "B": "blue"
}


# ==========================
# Pattern Presets
# ==========================

PATTERN_PRESETS = {
    "Superflip":
        "U R2 F B R B2 R U2 L B2 R U' D' R2 F R' L B2 U2 F2",

    "Checkerboard":
        "U2 D2 F2 B2 R2 L2",

    "Cube in a Cube in a Cube":
        "B' L' B' U' R2 D' R U B L2 B D' L B' U B R F'",

    "Flower":
        "R2 D2 R2 U2 R2 F2 U2 D2 F2 U2",

    "T-Perm":
        "R U R' U' R' F R2 U' R' U' R U R' F'",
}

def solved_cube():

    return {
        f: [[f for _ in range(3)] for _ in range(3)]
        for f in FACES
    }



# ==========================
# Cube Model
# ==========================

class Cube:

    def __init__(self):

        self.state = solved_cube()



    def reset(self):

        self.state = solved_cube()



    def get_face_str(self):

        s = ""

        for f in "URFDLB":

            for row in self.state[f]:

                for c in row:

                    s += c

        return s



    def rotate_face(self, face, cw=True):

        m = self.state[face]

        if cw:

            self.state[face] = [
                list(row)
                for row in zip(*m[::-1])
            ]

        else:

            self.state[face] = [
                list(row)
                for row in zip(*m)
            ][::-1]



    def move(self, move):

        face = move[0]

        # Handle double turns
        if move.endswith("2"):

            self.move(face)
            self.move(face)
            return


        # Handle prime moves
        prime = move.endswith("'")

        cw = not prime


        if face == "U":
            self.U(cw)

        elif face == "D":
            self.D(cw)

        elif face == "F":
            self.F(cw)

        elif face == "B":
            self.B(cw)

        elif face == "R":
            self.R(cw)

        elif face == "L":
            self.L(cw)



    def U(self,cw):

        self.rotate_face("U",cw)

        for i in range(3):

            if cw:

                temp=self.state["F"][0][i]
                self.state["F"][0][i]=self.state["R"][0][i]
                self.state["R"][0][i]=self.state["B"][0][i]
                self.state["B"][0][i]=self.state["L"][0][i]
                self.state["L"][0][i]=temp

            else:

                temp=self.state["F"][0][i]
                self.state["F"][0][i]=self.state["L"][0][i]
                self.state["L"][0][i]=self.state["B"][0][i]
                self.state["B"][0][i]=self.state["R"][0][i]
                self.state["R"][0][i]=temp



    def D(self,cw):

        self.rotate_face("D",cw)

        for i in range(3):

            if cw:

                temp=self.state["F"][2][i]
                self.state["F"][2][i]=self.state["L"][2][i]
                self.state["L"][2][i]=self.state["B"][2][i]
                self.state["B"][2][i]=self.state["R"][2][i]
                self.state["R"][2][i]=temp

            else:

                temp=self.state["F"][2][i]
                self.state["F"][2][i]=self.state["R"][2][i]
                self.state["R"][2][i]=self.state["B"][2][i]
                self.state["B"][2][i]=self.state["L"][2][i]
                self.state["L"][2][i]=temp
    def F(self,cw):

        self.rotate_face("F",cw)

        for i in range(3):

            if cw:

                temp=self.state["U"][2][i]

                self.state["U"][2][i]=self.state["L"][2-i][2]

                self.state["L"][2-i][2]=self.state["D"][0][2-i]

                self.state["D"][0][2-i]=self.state["R"][i][0]

                self.state["R"][i][0]=temp


            else:

                temp=self.state["U"][2][i]

                self.state["U"][2][i]=self.state["R"][i][0]

                self.state["R"][i][0]=self.state["D"][0][2-i]

                self.state["D"][0][2-i]=self.state["L"][2-i][2]

                self.state["L"][2-i][2]=temp



    def B(self,cw):

        self.rotate_face("B",cw)

        for i in range(3):

            if cw:

                temp=self.state["U"][0][i]

                self.state["U"][0][i]=self.state["R"][i][2]

                self.state["R"][i][2]=self.state["D"][2][2-i]

                self.state["D"][2][2-i]=self.state["L"][2-i][0]

                self.state["L"][2-i][0]=temp


            else:

                temp=self.state["U"][0][i]

                self.state["U"][0][i]=self.state["L"][2-i][0]

                self.state["L"][2-i][0]=self.state["D"][2][2-i]

                self.state["D"][2][2-i]=self.state["R"][i][2]

                self.state["R"][i][2]=temp



    def R(self,cw):

        self.rotate_face("R",cw)

        for i in range(3):

            if cw:

                temp=self.state["U"][i][2]

                self.state["U"][i][2]=self.state["F"][i][2]

                self.state["F"][i][2]=self.state["D"][i][2]

                self.state["D"][i][2]=self.state["B"][2-i][0]

                self.state["B"][2-i][0]=temp


            else:

                temp=self.state["U"][i][2]

                self.state["U"][i][2]=self.state["B"][2-i][0]

                self.state["B"][2-i][0]=self.state["D"][i][2]

                self.state["D"][i][2]=self.state["F"][i][2]

                self.state["F"][i][2]=temp



    def L(self,cw):

        self.rotate_face("L",cw)

        for i in range(3):

            if cw:

                temp=self.state["U"][i][0]

                self.state["U"][i][0]=self.state["B"][2-i][2]

                self.state["B"][2-i][2]=self.state["D"][i][0]

                self.state["D"][i][0]=self.state["F"][i][0]

                self.state["F"][i][0]=temp


            else:

                temp=self.state["U"][i][0]

                self.state["U"][i][0]=self.state["F"][i][0]

                self.state["F"][i][0]=self.state["D"][i][0]

                self.state["D"][i][0]=self.state["B"][2-i][2]

                self.state["B"][2-i][2]=temp
    def copy(self):

        new_cube = Cube()

        for face in FACES:
            for i in range(3):
                for j in range(3):
                    new_cube.state[face][i][j] = self.state[face][i][j]

        return new_cube



# ==========================
# GUI
# ==========================

class CubeApp:


    def __init__(self, root):

        self.root=root

        self.root.title(
            "Rubik's Cube Simulator + Robot"
        )


        self.cube = Cube()          # Display cube
        self.robot_cube = Cube()    # Real robot state

        self.paint_color="white"

        self.buttons={}



        # Arduino

        try:

            self.arduino=serial.Serial(
                COM_PORT,
                115200,
                timeout=2
            )

            time.sleep(2)

            print("Arduino connected")


        except Exception as e:

            self.arduino=None

            print(
                "Arduino not connected:",
                e
            )

        # Solve timer
        self.solve_start_time = None
        self.solve_timer_running = False
        self.solve_timer_job = None



        self.frame=tk.Frame(root)

        self.frame.pack()


        self.draw_net()



        # Main buttons

        control=tk.Frame(root)

        control.pack()


        tk.Button(
            control,
            text="Scramble",
            command=self.scramble
        ).pack(side=tk.LEFT)
        


        tk.Button(
            control,
            text="Reset",
            command=self.reset
        ).pack(side=tk.LEFT)


        tk.Button(
            control,
            text="Solve",
            command=self.solve
        ).pack(side=tk.LEFT)
        tk.Button(
            control,
            text="GO",
            command=self.execute_moves
        ).pack(side=tk.LEFT)

        # Pattern preset dropdown
        tk.Label(
            control,
            text=" Pattern:"
        ).pack(side=tk.LEFT, padx=(10, 2))

        self.pattern_var = tk.StringVar()
        self.pattern_var.set("Select Pattern")

        self.pattern_menu = tk.OptionMenu(
            control,
            self.pattern_var,
            "Select Pattern",
            *PATTERN_PRESETS.keys(),
            command=self.load_pattern
        )
        self.pattern_menu.pack(side=tk.LEFT)


        self.moveLabel = tk.Label(
            root,
            text="Moves: ",
            font=("Arial",12)
        )

        self.moveLabel.pack()

        # Solve timer
        self.timerLabel = tk.Label(
            root,
            text="Solve Time: 0.000 s",
            font=("Arial", 14, "bold")
        )

        self.timerLabel.pack(pady=5)



        # Colors

        colors=tk.Frame(root)

        colors.pack()


        for c in COLORS.values():

            tk.Button(
                colors,
                bg=c,
                width=3,
                height=2,
                command=lambda col=c:self.set_color(col)
            ).pack(side=tk.LEFT)



        # Speed controls

        settings=tk.Frame(root)

        settings.pack(pady=10)



        tk.Label(
            settings,
            text="Motor Speed"
        ).grid(row=0,column=0)


        self.speed_entry=tk.Entry(
            settings,
            width=8
        )

        self.speed_entry.insert(
            0,
            str(motorSpeed)
        )

        self.speed_entry.grid(
            row=0,
            column=1
        )


        tk.Button(
            settings,
            text="Set Speed",
            command=self.change_speed
        ).grid(
            row=0,
            column=2
        )



        tk.Label(
            settings,
            text="Move Delay ms"
        ).grid(row=1,column=0)


        self.delay_entry=tk.Entry(
            settings,
            width=8
        )

        self.delay_entry.insert(
            0,
            str(moveInterval)
        )

        self.delay_entry.grid(
            row=1,
            column=1
        )


        tk.Button(
            settings,
            text="Set Delay",
            command=self.change_delay
        ).grid(
            row=1,
            column=2
        )



        # Robot buttons - all 6 faces

        motors = tk.Frame(root)
        motors.pack(pady=10)

        button_colors = {
            "U": "white",
            "R": "red",
            "F": "green",
            "D": "yellow",
            "L": "orange",
            "B": "blue"
        }

        for move in ["U", "R", "F", "D", "L", "B"]:

            button = tk.Button(
                motors,
                text=move,
                width=5,
                height=2,
                bg=button_colors[move],
                activebackground=button_colors[move],
                fg="black" if move in ["U", "D"] else "white",
                font=("Arial", 12, "bold")
            )

            button.pack(side=tk.LEFT, padx=3)

            # Left click = clockwise
            button.bind(
                "<Button-1>",
                lambda e, m=move: self.robot_move(m)
            )

            # Right click = counter-clockwise
            button.bind(
                "<Button-3>",
                lambda e, m=move: self.robot_move(m + "'")
            )


            root.bind(
                "<Key>",
                self.keypress
            )
    # ==========================
    # Speed / Delay Controls
    # ==========================

    def change_speed(self):

        global motorSpeed

        try:

            motorSpeed=int(
                self.speed_entry.get()
            )

            print(
                "New motor speed:",
                motorSpeed
            )

            self.set_speed(
                motorSpeed
            )


        except:

            print(
                "Invalid speed"
            )



    def change_delay(self):

        global moveInterval

        try:

            moveInterval=int(
                self.delay_entry.get()
            )

            print(
                "New move delay:",
                moveInterval
            )


        except:

            print(
                "Invalid delay"
            )



    def set_speed(self,speed):

        if self.arduino:

            command=f"SPEED {speed}\n"

            print(
                "Sending:",
                command.strip()
            )


            self.arduino.write(
                command.encode()
            )


            start=time.time()


            while time.time()-start < 2:

                if self.arduino.in_waiting:

                    reply=(
                        self.arduino.readline()
                        .decode()
                        .strip()
                    )


                    print(
                        "Arduino:",
                        reply
                    )


                    if reply=="OK":

                        break



    # ==========================
    # Cube Drawing
    # ==========================

    def draw_net(self):

        layout={

            "U":(0,3),
            "L":(3,0),
            "F":(3,3),
            "R":(3,6),
            "B":(3,9),
            "D":(6,3)

        }


        for face in FACES:


            r,c=layout[face]


            for i in range(3):

                for j in range(3):


                    b=tk.Button(
                        self.frame,
                        width=3,
                        height=2,
                        bg=COLORS[face],
                        command=lambda f=face,x=i,y=j:
                        self.paint(f,x,y)
                    )


                    b.grid(
                        row=r+i,
                        column=c+j
                    )


                    self.buttons[
                        (face,i,j)
                    ]=b



        self.update_ui()



    def update_ui(self):

        for f in FACES:

            for i in range(3):

                for j in range(3):

                    self.buttons[
                        (f,i,j)
                    ].config(
                        bg=COLORS[
                            self.cube.state[f][i][j]
                        ]
                    )



    # ==========================
    # Robot Movement
    # ==========================

    def robot_move(self, move):

        print("Sending:", move)

        # Update simulator
        self.cube.move(move)
        self.update_ui()
        self.root.update()

        if self.arduino:

            self.arduino.write((move + "\n").encode())

            start = time.time()

            while time.time() - start < 5:

                if self.arduino.in_waiting:

                    reply = self.arduino.readline().decode().strip()

                    if reply == "OK":
                        break

        # For a manually triggered move there is no queued next move,
        # so this is intentionally the only pause after completion.
        # (The queued GO execution uses finish_move() below.)
        time.sleep(moveInterval / 1000)


    # ==========================
    # Painting
    # ==========================

    def set_color(self,color):

        self.paint_color=color



    def paint(self,f,i,j):

        for key,value in COLORS.items():

            if value==self.paint_color:

                self.cube.state[f][i][j]=key


        self.update_ui()



    # ==========================
    # Keyboard
    # ==========================

    def keypress(self,event):

        key=event.char


        if key.upper() in "URFDLB":

            self.cube.move(key)

            self.update_ui()



    # ==========================
    # Scramble / Reset
    # ==========================

    def scramble(self):

        self.pending_moves = []

        faces = "URFDLB"
        modifiers = ["", "'", "2"]

        last_face = ""

        while len(self.pending_moves) < 20:

            face = random.choice(faces)

            if face == last_face:
                continue

            move = face + random.choice(modifiers)

            self.pending_moves.append(move)
            last_face = face


        print("Scramble:")
        print(" ".join(self.pending_moves))


        # Reset display to solved
        self.cube.reset()

        # Show preview of scramble
        # Do not move simulator yet
        # GO button will animate it

        self.update_ui()


        self.moveLabel.config(
            text="Moves: " + " ".join(self.pending_moves)
        )
        

    def reset(self):

        self.cube.reset()

        self.pending_moves = []

        self.update_ui()

        self.moveLabel.config(
            text="Moves: "
        )

        if hasattr(self, "pattern_var"):
            self.pattern_var.set("Select Pattern")
        



    # ==========================
    # Kociemba
    # ==========================

    def solve(self):

        if not kociemba:
            print("Install kociemba first")
            return


        try:

            solution = kociemba.solve(
                self.cube.get_face_str()
            )

            self.pending_moves = solution.split()


            print("Solution queued:")
            print(self.pending_moves)


          


            self.update_ui()


            self.moveLabel.config(
                text="Moves: " + " ".join(self.pending_moves)
            )


        except Exception as e:

            print(
                "Solver error:",
                e
            )


    def load_pattern(self, pattern_name):

        if pattern_name == "Select Pattern":
            return

        algorithm = PATTERN_PRESETS.get(pattern_name)

        if not algorithm:
            return

        self.pending_moves = algorithm.split()

        # Reset the displayed cube so the pattern starts from solved.
        self.cube.reset()
        self.update_ui()

        self.moveLabel.config(
            text="Moves: " + " ".join(self.pending_moves)
        )

        print(f"Pattern selected: {pattern_name}")
        print("Moves:", " ".join(self.pending_moves))


    def execute_moves(self):

        if not hasattr(self, "pending_moves") or len(self.pending_moves) == 0:
            print("No moves queued")
            return

        # Do not allow a second GO press to start another timer/sequence.
        if getattr(self, "solve_timer_running", False):
            print("Solve already running")
            return

        print("Executing:")
        print(self.pending_moves)

        self.execute_index = 0
        self.execute_queue = self.pending_moves.copy()

        # Timer starts immediately before the first move is sent.
        self.solve_start_time = time.monotonic()
        self.solve_timer_running = True
        self.update_solve_timer()

        self.run_next_move()


    def update_solve_timer(self):

        if not self.solve_timer_running:
            return

        elapsed = time.monotonic() - self.solve_start_time

        self.timerLabel.config(
            text=f"Solve Time: {elapsed:.3f} s"
        )

        self.solve_timer_job = self.root.after(
            10,
            self.update_solve_timer
        )


    def stop_solve_timer(self):

        if self.solve_start_time is None:
            return

        elapsed = time.monotonic() - self.solve_start_time

        self.solve_timer_running = False

        if self.solve_timer_job is not None:
            try:
                self.root.after_cancel(self.solve_timer_job)
            except Exception:
                pass

            self.solve_timer_job = None

        self.timerLabel.config(
            text=f"Solve Time: {elapsed:.3f} s"
        )

        print(f"Solve finished in {elapsed:.3f} seconds")



    def run_next_move(self):

        if self.execute_index >= len(self.execute_queue):

            print("Finished")

            self.pending_moves = []

            self.moveLabel.config(
                text="Moves: "
            )

            return


        move = self.execute_queue[self.execute_index]

        print("Sending:", move)


        # Update simulator immediately
        self.cube.move(move)
        self.update_ui()

        # Force tkinter redraw
        self.root.update()


        # Send to Arduino
        if self.arduino:

            self.arduino.write(
                (move + "\n").encode()
            )


            # Wait for Arduino response without freezing GUI
            self.wait_for_arduino(move)

        else:

            self.finish_move()



    def wait_for_arduino(self, move):

        if self.arduino.in_waiting:

            reply = (
                self.arduino
                .readline()
                .decode()
                .strip()
            )

            if reply == "OK":
                self.finish_move()

                return


        # Check again in 10ms
        self.root.after(
            10,
            lambda:self.wait_for_arduino(move)
        )



    def finish_move(self):

        # The Arduino has just confirmed that the move is complete.
        # If this was the final move, stop the solve timer NOW.
        self.execute_index += 1

        if self.execute_index >= len(self.execute_queue):
            self.stop_solve_timer()
            self.run_next_move()
            return

        # Start the interval timer NOW, so moveInterval is always the
        # time from the END of this move to the START of the next move.

        # Use a monotonic clock so system clock adjustments cannot
        # affect the timing.
        next_start = time.monotonic() + (moveInterval / 1000.0)

        def start_next_move():
            remaining = next_start - time.monotonic()

            if remaining <= 0:
                self.run_next_move()
            else:
                # Re-check shortly if Tkinter woke up early.
                self.root.after(
                    max(1, int(remaining * 1000)),
                    start_next_move
                )

        self.root.after(
            moveInterval,
            start_next_move
        )


# ==========================
# Start
# ==========================

if __name__=="__main__":


    root=tk.Tk()


    app=CubeApp(root)


    # Send starting speed after GUI loads

    if app.arduino:

        app.set_speed(
            motorSpeed
        )


    root.mainloop()