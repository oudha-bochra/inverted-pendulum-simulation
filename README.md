# ⚖️ Inverted Pendulum Balance Simulation using PID Controller

This project simulates a **cart–pole system (inverted pendulum)** controlled by a PID feedback loop.  
The goal is to keep the pendulum balanced in an upright position (θ = 0°) by applying a horizontal force to the cart.  
This classical control problem demonstrates nonlinear system stabilization — one of the most important topics in control engineering and embedded systems research.

---

## 🎯 Objective
To design and simulate a **PID controller** capable of balancing an inverted pendulum system by minimizing angular deviation and maintaining cart stability.

---

## ⚙️ Model Description

The inverted pendulum is modeled using **Newton–Euler equations**:

\[
ẍ = \frac{F + mL(θ̇^2 \sinθ - θ̈ \cosθ)}{M + m(1 - \cos^2θ)}
\]
\[
θ̈ = \frac{g \sinθ - \cosθ((F + mL θ̇^2 \sinθ)/(M + m(1 - \cos^2θ)))}{L(4/3 - (m \cos^2θ)/(M + m(1 - \cos^2θ)))}
\]

Where:
- \( M \): mass of cart  
- \( m \): mass of pendulum  
- \( L \): length of pendulum  
- \( F \): control force  
- \( θ \): pendulum angle  

The **PID controller** computes the control force \( F \) as:
\[
F = K_p e + K_i \int e \,dt + K_d \frac{de}{dt}
\]
where \( e = 0 - θ \).

---

## 🧰 Tools & Libraries
- **Python 3 (Spyder / Anaconda)**
- **NumPy** – for numerical computation  
- **Matplotlib** – for plotting and visualization  

---

## 📊 Results
The figure below shows the system response, including:
- Pendulum angle (°)  
- Cart position (m)  
- Control force (N)  

![Inverted Pendulum Results](images/pendulum_results.png)

**Observations:**
- The pendulum starts at 10° and stabilizes to 0° smoothly.  
- The cart moves slightly to correct imbalance.  
- The control force remains stable without overshoot peaks.  
- The system shows realistic nonlinear dynamics and feedback correction.

---

## 📂 Project Structure    

inverted-pendulum-simulation/
├─ src/
│ └─ inverted_pendulum.py
├─ images/
│ └─ pendulum_results.png
├─ docs/
│ └─ Inverted_Pendulum_Report.pdf
├─ README.md
└─ LICENSE

    

---

## 🧾 Report
A detailed academic report including **Objective**, **Model**, **Results**, and **Conclusion**  
is available in the [`docs/`](docs/Inverted_Pendulum_Report.pdf) folder.

---

## 👩‍💻 Author
**Bochra Oudha**  
Master’s Student in Embedded Systems  
October 2025

---

## 📜 License
This project is released under the **MIT License**.


