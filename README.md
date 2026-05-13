# DigiBank Smart City Security Automation 

This repository contains a **Secure-by-Design** smart city infrastructure prototype, developed to showcase the integration of **Zero-Trust architecture** with **Gang of Four (GoF) Design Patterns**. The project focuses on resilient digital banking services and autonomous IoT management.

##  Project Overview
In a modern smart city ecosystem, traditional perimeter-based security is insufficient. This project demonstrates a migration from a vulnerable legacy monolithic system to a modular, self-defending architecture.

### Key Highlights
* **Zero-Trust Methodology:** "Never Trust, Always Verify" approach applied to every transaction.
* **Active Threat Mitigation:** Real-time defense against volumetric SYN Flood attacks (simulated via **Kali Linux**).
* **Hybrid-Cloud Architecture:** Secure edge-to-cloud communication modeled with **Ngrok** tunneling.

---

##  System Architecture (UML)

The system's integrity is grounded in rigorous architectural modeling.

### 1. Zero-Trust Authentication Flow
The sequence diagram illustrates the multi-stage authentication process, ensuring no actor is granted access without dynamic verification.

![Sequence Diagram](./docs/figures/fig8.png)

### 2. Logic and Interaction
Detailed Use Case and Class diagrams define the modular boundaries and decoupled components of the ecosystem.

![Use Case](./docs/figures/fig2_usecase.drawio.png)

---

##  Design Patterns Implementation

| Pattern | Functional Role in the Ecosystem |
| :--- | :--- |
| **Chain of Responsibility** | Operates as an **Application-Layer Firewall**, filtering requests through Auth, RBAC, and DDoS validation checks. |
| **Strategy** | Decouples financial protocols (**Fiat vs. Crypto**), allowing the system to scale without modifying core banking logic. |
| **Observer** | Decouples the security alerting system. Triggers real-time SOC updates and automated forensic email reports asynchronously. |
| **State** | Manages autonomous IoT behaviors, implementing an **Auto-Lock Security Protocol** for critical infrastructure. |
| **Facade** | Centralizes the complexity of back-end security chains, providing a unified interface for the GUI dashboards. |

---

##  Cybersecurity Simulation & Penetration Testing

### Vulnerability Assessment
To establish a baseline, a legacy executable system was tested. Under a volumetric payload of **28M+ packets**, the unprotected system suffered total connection failure.

### The Solution: Active Mitigation
The Python-based prototype, utilizing the **Chain of Responsibility**, successfully absorbed the same attack frequency.
* **Reconnaissance:** Service fingerprinting via **Nmap**.
* **Attack Simulation:** Volumetric SYN Flood via **hping3 (Kali Linux)**.
* **Response:** Automated `[FIREWALL_ALERT]` status and real-time telemetry updates in the SOC Dashboard.

### SOC Dashboard Monitoring
![SOC Normal State](./docs/figures/fig10.png)
![SOC Mitigation State](./docs/figures/fig11.png)

---

##  Getting Started

### Prerequisites
* Python 3.10+
* CustomTkinter
* Psutil

### Installation
1. Clone the repository: 
   ```bash
   git clone [https://github.com/aybukecnz/DigiBank-SmartCity-Security.git](https://github.com/aybukecnz/DigiBank-SmartCity-Security.git)

### Installation
1. Clone the repository: 
   ```bash
   git clone https://github.com/aybukecnz/DigiBank-SmartCity-Security.git

2. Install dependencies:
    pip install -r requirements.txt

3. Run the application:
    python main.py

### Ethics & Acknowledgements
This project was developed as a Cyber Security Term Project at Ostim Technical University.

Academic Integrity: The legacy system used for baseline vulnerability testing was provided for educational purposes.

Special Thanks: To my faculty advisors for their guidance on "Secure-by-Design" methodologies.