# Cryptographic Side-Channel Attack Simulator

A comprehensive educational project demonstrating real-world cryptographic side-channel attacks and quantum cryptanalysis techniques. This simulator includes interactive demonstrations of power analysis attacks, kleptographic vulnerabilities, and quantum computing threats to RSA encryption.

## 📋 Table of Contents
- [Features](#features)
- [Technologies](#technologies)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Attack Demonstrations](#attack-demonstrations)
- [Educational Purpose](#educational-purpose)

## ✨ Features

### 1. **DPA (Differential Power Analysis)**
- Attack on AES encryption using power consumption traces
- Simulates realistic power leakage during cryptographic operations
- Demonstrates how statistical correlation can recover encryption keys
- File: `dpa_aes_demo.py`

```bash
python dpa_aes_demo.py
```

**Features:**
- Simulates power traces based on the Hamming weight model
- Implements correlation analysis to recover the key
- Visualizes correlation for all possible key bytes
- Extends attack to all 16 bytes of the AES key

### 2. **SPA (Simple Power Analysis)**
- Attack on ECC (Elliptic Curve Cryptography) scalar multiplication
- Compares vulnerable implementations vs. protected algorithms
- File: `ecc_spa_demo.py`

```bash
# Basic usage (generates random key and uses Double-and-Add algorithm)
python ecc_spa_demo.py

# Try a more resistant algorithm
python ecc_spa_demo.py --algorithm montgomery_ladder

# Use a specific key and increase noise
python ecc_spa_demo.py --key "1101010100100011" --noise 0.2

# Save the resulting plot to a file
python ecc_spa_demo.py --save
```

**Algorithms:**
- Double-and-Add (standard, vulnerable implementation)
- Montgomery Ladder (more resistant to SPA attacks)
- Add-Subtract method with NAF representation

### 3. **Kleptographic RSA Attack**
- Demonstrates backdoored RSA key generation
- Shows how weak primes can leak the private key
- Simulates close-prime vulnerability exploitation
- File: `klepto_rsa_demo.py`

```bash
python klepto_rsa_demo.py
```

**Features:**
- Generates RSA key pairs with deliberately close prime factors
- Simulates covert backdoor in cryptographic implementation
- Demonstrates factorization attack exploitation
- Shows private key recovery from public key alone

### 4. **Quantum RSA (Shor's Algorithm)**
- Quantum circuit simulation for factoring RSA moduli
- Demonstrates order-finding quantum algorithms
- Shows how quantum computers threaten classical RSA
- File: `quantum_rsa_shor_demo.py`

```bash
python quantum_rsa_shor_demo.py
```

**Features:**
- Quantum order-finding algorithm (Shor's algorithm)
- Simulated quantum circuits using Cirq
- Classical order-finding for comparison
- RSA key recovery demonstration

### 5. **Interactive Dashboard**
- Streamlit-based web interface for all attack simulations
- Real-time visualization of power traces and results
- User-friendly attack parameter configuration
- File: `main.py`

```bash
streamlit run main.py
```

Then open `http://localhost:8501` in your browser.

## 🛠️ Technologies

- **Python 3.13**
- **Cryptography**: PyCryptodome, cryptography, rsa, sympy
- **Quantum Computing**: Cirq, Qiskit
- **Data Visualization**: Matplotlib, NumPy, Pandas
- **Interactive UI**: Streamlit
- **Utilities**: tqdm, NetworkX, SciPy

## 📦 Installation

### Prerequisites
- Python 3.13 or later
- pip package manager
- Git

### Setup

```bash
# Clone the repository
git clone https://github.com/ragurajakrishnan15/Side-Channel-Attack-Demos.git
cd Side-Channel-Attack-Demos

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.\.venv\Scripts\Activate.ps1
# On Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## 🚀 Usage

### Run Individual Demos

```bash
# DPA Attack on AES
python dpa_aes_demo.py

# SPA Attack on ECC
python ecc_spa_demo.py --algorithm double_and_add --length 96 --noise 0.1

# Kleptographic RSA Attack
python klepto_rsa_demo.py

# Quantum RSA (Shor's Algorithm)
python quantum_rsa_shor_demo.py
```

### Run Interactive Dashboard

```bash
# Launch Streamlit web interface
streamlit run main.py
```

## 📁 Project Structure

```
Side-Channel-Attack-Demos/
├── dpa_aes_demo.py              # DPA attack on AES encryption
├── ecc_spa_demo.py              # SPA attack on ECC
├── klepto_rsa_demo.py           # Kleptographic RSA attack
├── quantum_rsa_shor_demo.py     # Quantum RSA factorization
├── main.py                      # Streamlit interactive dashboard
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── public.pem                   # Example RSA public key
├── .secret_leak.pem             # Example leaked private key
├── dpa_attack_results.png       # Sample DPA visualization
├── Report.pdf                   # Academic report
└── Side_Channel_Attacks_Presentation.pptx  # Project presentation
```

## 🔐 Attack Demonstrations

### DPA Attack Mechanics
1. **Collect power traces** from multiple AES encryptions with different plaintexts
2. **Hypothesis generation** for each possible key byte (0-255)
3. **Correlation analysis** between predicted and actual power consumption
4. **Key recovery** - the correct key byte shows highest correlation

### SPA Attack Mechanics
1. **Generate power trace** during ECC scalar multiplication
2. **Analyze trace pattern** to identify point additions vs. doublings
3. **Recover bits** from power consumption differences
4. **Key reconstruction** from recovered bit patterns

### Kleptographic Attack Mechanics
1. **Weak prime generation** - primes positioned close together
2. **Private key leak** - relationship can be exploited with public key
3. **Factorization** - finding primes near √n
4. **Full key recovery** - reconstruct private exponent d

### Quantum Attack (Shor's Algorithm)
1. **Order finding** - find r where x^r ≡ 1 (mod N)
2. **Quantum circuits** - superposition and entanglement
3. **Phase estimation** - extract order from quantum state
4. **Factor recovery** - use order to find p and q factors

## 📚 Educational Purpose

This project teaches:
- How **power consumption** leaks cryptographic secrets
- **Timing attacks** on cryptographic implementations
- **Quantum computing** threats to RSA
- **Backdoor vulnerabilities** in cryptographic systems
- **Defense mechanisms** against side-channel attacks
- **Post-Quantum Cryptography** alternatives

Key countermeasures to implement in real systems:
- Constant-time operations
- Power and timing randomization
- Masking/blinding techniques
- Regular operation sequences
- Hardware-based protections

## ⚠️ Disclaimer

This project is **for educational purposes only**. The demonstrations use simplified models and small key sizes for clarity. Real cryptographic systems have additional protections. Do not use this code for actual attacks on real systems.

## 📖 References

- Kocher, P., Jaffe, J., Jun, B. (1999). "Differential Power Analysis." Advances in Cryptology — CRYPTO' 99.
- Brier, E., Joye, M. (2002). "Weierstraß Elliptic Curves and Side-Channel Attacks." Public Key Cryptography.
- Shor, P. W. (1994). "Algorithms for quantum computation: Discrete logarithms and factoring."
- SafeCurves: https://safecurves.cr.yp.to/

## 👨‍💻 Author

Ragu Raja Krishnan

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

---

**Keywords**: Cryptography, Side-Channel Attacks, Power Analysis, Quantum Computing, Security, RSA, AES, ECC, Educational
3. Young, A., Yung, M. (1996). "The Dark Side of Black-Box Cryptography, or: Should we trust Capstone?" Advances in Cryptology — CRYPTO '96.

## Disclaimer

These demonstrations are provided for educational purposes only. Use of these techniques against real systems without permission is illegal and unethical. The authors assume no liability for misuse of this information.