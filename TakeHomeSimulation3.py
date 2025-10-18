import matplotlib.pyplot as plt
import matplotlib.animation as animation
from dataclasses import dataclass
import numpy as np

MAX_TORQUE = 250
MAX_RPM = 8000
RAMP_RATE = 200
CONVERSION = 9000

@dataclass
class State:
    rpm: float = 0.0
    torque: float = 0.0
    power: float = 0.0
    time: float = 0.0

def step(state: State) -> State:
    rpm = min(state.rpm + RAMP_RATE, MAX_RPM)

    # Torque typically decreases linearly with speed
    torque = MAX_TORQUE * (1 - rpm / MAX_RPM)
    torque = max(torque, 0)
    power = torque * rpm / CONVERSION

    time = state.time + 0.1

    return State(rpm, torque, power, time)

state = State()
times, torques, powers, rpms = [], [], [], []


fig, ax = plt.subplots(figsize=(5, 3), dpi=150)
ax.set_xlim(0, MAX_RPM)
ax.set_ylim(0, MAX_TORQUE * 1.2)
ax.set_xlabel("RPM")
ax.set_ylabel("Torque (Nm) / Power (kW)")
ax.set_title("Motor Torque and Power Curve")
ax.grid(True)

(line_torque,) = ax.plot([], [], color="royalblue", lw=2, label="Torque (Nm)")
(line_power,) = ax.plot([], [], color="crimson", lw=2, label="Power (kW)")
(point_torque,) = ax.plot([], [], "bo")
(point_power,) = ax.plot([], [], "ro")
ax.legend()

def animate(i):
    global state
    if state.rpm >= MAX_RPM:
        return line_torque, line_power, point_torque, point_power

    state = step(state)
    times.append(state.time)
    torques.append(state.torque)
    powers.append(state.power / 1000)
    rpms.append(state.rpm)

    line_torque.set_data(rpms, torques)
    line_power.set_data(rpms, powers)
    point_torque.set_data(state.rpm, state.torque)
    point_power.set_data(state.rpm, state.power / 1000)

    return line_torque, line_power, point_torque, point_power
ani = animation.FuncAnimation(fig, animate, interval=50, blit=True)
plt.show()