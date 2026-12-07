from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# ==========================================
# 1. HARDWARE & DRIVEBASE SETUP
# ==========================================
hub = PrimeHub()

right_motor = Motor(Port.B, Direction.CLOCKWISE)
left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE)
attach_top = Motor(Port.D, Direction.COUNTERCLOCKWISE)   # Top/front gear
attach_side = Motor(Port.A, Direction.COUNTERCLOCKWISE)  # Side motor

robot = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=130)
robot.use_gyro(True)

DEFAULT_SPEED = 450
DEFAULT_ACCEL = 450

def reset_drive_settings():
    robot.settings(
        straight_speed=DEFAULT_SPEED,
        straight_acceleration=DEFAULT_ACCEL,
        turn_rate=180,
        turn_acceleration=360
    )

reset_drive_settings()

# ==========================================
# 2. MISSION RUNS
# ==========================================
def round_1():
    """Left Launch: M01 Drone Survey (30 pts)"""
    robot.settings(straight_speed=750)
    robot.straight(600)
    wait(200)
    robot.settings(straight_speed=550)
    robot.straight(-600)
    reset_drive_settings()

def round_2():
    """Left Launch: M02 Exploding Seeds (30 pts)"""
    robot.settings(straight_speed=750)
    robot.straight(180)
    robot.turn(285)  # Fixed: removed extra positional argument
    robot.straight(200)
    attach_side.run_angle(1000, 160)
    robot.straight(-400)
    reset_drive_settings()

def round_3():
    """Left Launch: M04 Lucky Leaves + M05 Reaching Roots + M08/M09"""
    # 1. Drive to M04 Lucky Leaves & sweep gently
    robot.straight(620)
    robot.settings(straight_speed=160)
    robot.straight(140)
    robot.turn(-25)
    robot.turn(25)

    # 2. Drive to M05 Reaching Roots & flip over with Side Motor (Port A)
    robot.settings(straight_speed=350)
    robot.straight(150)
    robot.turn(45)
    robot.straight(180)
    attach_side.run_angle(250, 140)
    wait(200)
    attach_side.run_angle(250, -140)

    # 3. Angle to M08 Tangled & M09 Research Platform Seed with Top Motor (Port D)
    robot.turn(35)
    robot.straight(140)
    attach_top.run_angle(300, 160)
    wait(200)
    attach_top.run_angle(300, -160)

    # 4. Return fast to Left Launch
    robot.settings(straight_speed=550)
    robot.straight(-140)
    robot.turn(-80)
    robot.straight(-880)
    reset_drive_settings()

def round_4():
    """Left Launch: M03 Flip the Rock (30 pts)"""
    robot.settings(straight_speed=220)
    robot.straight(410)
    wait(200)
    robot.straight(-410)
    reset_drive_settings()

def round_5():
    """Left Launch: Spare / Clean-up Run"""
    robot.straight(600)
    robot.settings(straight_speed=550)
    robot.straight(-600)
    reset_drive_settings()

def transition_to_right():
    """Cross field from Left Launch to Right Launch"""
    robot.settings(straight_speed=550)
    robot.straight(500)
    robot.turn(90)
    robot.straight(1550)
    robot.turn(90)
    robot.straight(500)
    reset_drive_settings()

def round_6():
    """Right Launch: M12 Forest Elder (30 pts)"""
    robot.straight(580)
    robot.turn(-35)
    robot.straight(200)
    attach_side.run_angle(150, 95)
    wait(300)
    robot.settings(straight_speed=550)
    robot.straight(-200)
    robot.turn(35)
    robot.straight(-580)
    reset_drive_settings()

def round_7():
    """Right Launch: M06 Leafcutter Frenzy + M07 Humongous Fungus"""
    robot.straight(820)
    robot.turn(-45)
    robot.settings(straight_speed=150)
    robot.straight(280)
    attach_top.run_angle(250, -160)
    wait(200)
    robot.settings(straight_speed=550)
    robot.straight(-280)
    robot.turn(45)
    robot.straight(-820)
    reset_drive_settings()

def round_8():
    """Right Launch: M13 Keystone Species on Bottom-Right City Dock (30 pts)"""
    robot.settings(straight_speed=300)
    robot.straight(260)
    robot.turn(-35)
    robot.straight(120)
    attach_top.run_angle(200, 75)
    wait(200)
    attach_top.run_angle(200, -75)
    robot.settings(straight_speed=450)
    robot.straight(-120)
    robot.turn(35)
    robot.straight(-260)
    reset_drive_settings()

def round_9():
    """Right Launch: M15 Biocentric Architecture on Middle Mine Dock (40 pts)"""
    robot.settings(straight_speed=400)
    robot.straight(480)
    robot.turn(-55)
    robot.straight(260)
    robot.settings(straight_speed=180)
    robot.straight(110)
    wait(150)
    attach_top.run_angle(250, 150)
    wait(200)
    attach_top.run_angle(250, -150)
    robot.settings(straight_speed=500)
    robot.straight(-110)
    robot.turn(55)
    robot.straight(-740)
    reset_drive_settings()

# ==========================================
# 3. HUB MENU LOOP
# ==========================================
runs = [
    ("1", round_1),
    ("2", round_2),
    ("3", round_3),
    ("4", round_4),
    ("5", round_5),
    ("T", transition_to_right),
    ("6", round_6),
    ("7", round_7),
    ("8", round_8),
    ("9", round_9),
]

choice = 0
hub.system.set_stop_button(Button.BLUETOOTH)

while True:
    label, selected_function = runs[choice]
    hub.display.char(label)

    pressed = []
    while not pressed:
        pressed = hub.buttons.pressed()
        wait(20)

    if Button.RIGHT in pressed:
        choice = (choice + 1) % len(runs)
        wait(200)
    elif Button.LEFT in pressed:
        choice = (choice - 1) % len(runs)
        wait(200)
    elif Button.CENTER in pressed:
        hub.light.on(Color.GREEN)
        hub.imu.reset_heading(0)  # Zero out gyro before each run
        wait(300)
        selected_function()
        robot.stop()
        hub.light.on(Color.BLUE)
        choice = (choice + 1) % len(runs)
        wait(300)
