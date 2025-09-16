import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time

st.title("🎯 Physics Simulations: Pendulum & Spring-Mass System")

# Sidebar for system selection
system = st.sidebar.radio("Choose a system:", ["Pendulum", "Spring-Mass"])

# ----------------- PENDULUM -----------------
if system == "Pendulum":
    st.header("⏳ Pendulum Simulation")
    st.write("The period of a simple pendulum is given by:")
    st.latex(r"T = 2 \pi \sqrt{\frac{L}{g}}")

    # Inputs
    L = st.slider("Length of pendulum (m)", 0.1, 5.0, 1.0, 0.1)
    g = st.slider("Gravity (m/s²)", 1.0, 20.0, 9.8, 0.1)
    amplitude = st.slider("Amplitude (degrees)", 5, 45, 20)
    speed = st.slider("Animation speed (s per frame)", 0.01, 0.2, 0.05)

    # Period
    T = 2 * np.pi * np.sqrt(L / g)
    st.write(f"**Pendulum Period (T): {T:.2f} seconds**")

    # Convert amplitude to radians
    theta0 = np.radians(amplitude)

    placeholder = st.empty()
    steps = 300
    for i in range(steps):
        t = i * T / steps
        theta = theta0 * np.cos(2*np.pi*t/T)
        
        x = L * np.sin(theta)
        y = -L * np.cos(theta)
        
        fig, ax = plt.subplots(figsize=(4,4))
        ax.set_xlim(-L-0.5, L+0.5)
        ax.set_ylim(-L-0.5, 0.5)
        ax.set_aspect('equal')
        ax.axis('off')
        
        ax.plot([0, x], [0, y], 'k-', lw=2)   # string
        ax.plot(x, y, 'o', markersize=20, color="blue")  # bob
        ax.plot([0], [0], 'ko')  # pivot
        
        placeholder.pyplot(fig)
        plt.close(fig)
        time.sleep(speed)

# ----------------- SPRING-MASS -----------------
elif system == "Spring-Mass":
    st.header("🌀 Spring-Mass Simulation")
    st.write("The motion of a mass-spring system is governed by:")
    st.latex(r"x(t) = A \cos(\omega t)")
    st.latex(r"v(t) = -A \omega \sin(\omega t)")
    st.latex(r"PE(t) = \tfrac{1}{2} k x(t)^2")

    # Inputs
    m = st.slider("Mass (kg)", 0.1, 5.0, 1.0, 0.1)
    k = st.slider("Spring constant k (N/m)", 1.0, 50.0, 10.0, 0.5)
    A = st.slider("Amplitude A (m)", 0.05, 1.0, 0.2, 0.01)
    speed = st.slider("Animation speed (s per frame)", 0.01, 0.2, 0.05)

    # Angular frequency
    omega = np.sqrt(k/m)
    T = 2*np.pi/omega
    st.write(f"**Period (T): {T:.2f} seconds**")

    placeholder = st.empty()
    steps = 300
    for i in range(steps):
        t = i * T / steps
        x = A * np.cos(omega*t)
        v = -A * omega * np.sin(omega*t)
        PE = 0.5 * k * x**2

        fig, ax = plt.subplots(figsize=(6,3))
        ax.set_xlim(-A-0.5, A+0.5)
        ax.set_ylim(-0.5, 0.5)
        ax.axis('off')

        # Draw spring as a line
        ax.plot([0, x], [0, 0], 'k-', lw=2)
        # Draw mass as a block
        ax.add_patch(plt.Rectangle((x-0.1, -0.2), 0.2, 0.4, color="red"))

        # Add equilibrium line
        ax.axvline(0, color="gray", linestyle="--")

        # Show text info
        ax.text(-A-0.4, 0.3, f"x(t) = {x:.2f} m", fontsize=10)
        ax.text(-A-0.4, 0.15, f"v(t) = {v:.2f} m/s", fontsize=10)
        ax.text(-A-0.4, 0.0, f"PE = {PE:.2f} J", fontsize=10)

        placeholder.pyplot(fig)
        plt.close(fig)
        time.sleep(speed)
