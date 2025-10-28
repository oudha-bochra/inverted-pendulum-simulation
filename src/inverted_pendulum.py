"""
Inverted Pendulum Balance Simulation
Author: Bochra Oudha
Date: October 2025

Description:
    This simulation models an inverted pendulum mounted on a cart.
    A PID controller applies a horizontal force to keep the pendulum upright.
    The system is represented by nonlinear dynamic equations of motion.
"""

import numpy as np
import matplotlib.pyplot as plt

# --- Physical parameters ---
g = 9.81        # gravity (m/s^2)
M = 0.5         # cart mass (kg)
m = 0.2         # pendulum mass (kg)
L = 0.3         # pendulum length (m)
dt = 0.01       # time step (s)
t_end = 10      # simulation time (s)

# --- PID controller parameters ---
Kp = 80.0
Ki = 2.5
Kd = 20.0

# --- Initialization ---
theta = np.radians(10)   # initial pendulum angle (10 degrees)
theta_dot = 0.0          # angular velocity
x = 0.0                  # cart position
x_dot = 0.0              # cart velocity
integral = 0.0
prev_error = 0.0

# --- Data storage ---
time = np.arange(0, t_end, dt)
theta_list, x_list, control_list = [], [], []

# --- Simulation loop ---
for t in time:
    # PID error (target angle = 0)
    error = 0 - theta
    integral += error * dt
    derivative = (error - prev_error) / dt
    F = Kp * error + Ki * integral + Kd * derivative  # control force
    prev_error = error

    # Equations of motion (nonlinear)
    sin_t = np.sin(theta)
    cos_t = np.cos(theta)
    denom = M + m * (1 - cos_t**2)
    theta_ddot = (g * sin_t - cos_t * ((F + m * L * theta_dot**2 * sin_t) / denom)) / \
                 (L * (4/3 - (m * cos_t**2) / denom))
    x_ddot = (F + m * L * (theta_dot**2 * sin_t - theta_ddot * cos_t)) / denom

    # Update state
    theta += theta_dot * dt
    theta_dot += theta_ddot * dt
    x += x_dot * dt
    x_dot += x_ddot * dt

    # Store data
    theta_list.append(np.degrees(theta))
    x_list.append(x)
    control_list.append(F)

# --- Plot results ---
plt.figure(figsize=(10, 7))

plt.subplot(3, 1, 1)
plt.plot(time, theta_list, 'r', label='Pendulum Angle (deg)')
plt.axhline(0, color='k', linestyle='--')
plt.title("Inverted Pendulum Balance using PID Control")
plt.ylabel("Angle (°)")
plt.legend()
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(time, x_list, 'b', label='Cart Position (m)')
plt.ylabel("Position [m]")
plt.legend()
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(time, control_list, 'g', label='Control Force (N)')
plt.xlabel("Time [s]")
plt.ylabel("Force [N]")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
