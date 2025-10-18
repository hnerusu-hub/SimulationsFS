import matplotlib.pyplot as plt
import matplotlib.animation as animation
from dataclasses import dataclass
import numpy as np

rho = 1.225
CdA = 1.1
mass = 1000
a_accel = 2.0
a_brake = -4.0
dt = 0.05
accel_time = 10

@dataclass
class State:
    time: float = 0.0
    velocity: float = 0.0
    position: float = 0.0
    phase: str = "accel"


def step(state: State) -> State:
    drag = 0.5 * rho * CdA * state.velocity**2
    if state.phase == "accel":
        net_force = mass * a_accel - np.sign(state.velocity) * drag
        acceleration = net_force / mass
        velocity = state.velocity + acceleration * dt
        time = state.time + dt
        position = state.position + velocity * dt

        if time >= accel_time:
            return State(time, velocity, position, "brake")
        return State(time, velocity, position, "accel")
    else:
        net_force = mass * a_brake - np.sign(state.velocity) * drag
        acceleration = net_force / mass
        velocity = max(state.velocity + acceleration * dt, 0)
        time = state.time + dt
        position = state.position + velocity * dt
        return State(time, velocity, position, "brake")


state = State()
trajectory_x = []
trajectory_v = []

fig = plt.figure(figsize=(5, 3), dpi=150)
ax = fig.add_subplot(111)
ax.set_xlim(0, 200)
ax.set_ylim(-1, 30)
ax.set_xlabel("Position (m)")
ax.set_ylabel("Velocity (m/s)")
ax.set_title("Car Acceleration & Braking with Drag")
ax.grid(True)

(car_line,) = ax.plot([], [], lw=2, color="royalblue", label="Car Path")
(point,) = ax.plot([], [], "ro", label="Car")
ax.legend()


def animate(i):
    global state
    if state.velocity <= 0 and state.phase == "brake":
        return car_line, point
    state = step(state)
    trajectory_x.append(state.position)
    trajectory_v.append(state.velocity)
    car_line.set_data(trajectory_x, trajectory_v)
    point.set_data(state.position, state.velocity)
    return car_line, point


ani = animation.FuncAnimation(fig, animate, interval=30, blit=True)
plt.show()