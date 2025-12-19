# Cryptographic Side-Channel Attack Demonstrations

This repository contains educational demonstrations of side-channel attacks on common cryptographic implementations. These demonstrations are for **educational purposes only** and show how physical characteristics of cryptographic operations can leak sensitive information.

## Overview

Side-channel attacks exploit implementation details rather than cryptographic weaknesses, analyzing physical signals such as power consumption, electromagnetic emissions, timing, or acoustic emanations. These demonstrations simulate such attacks in a controlled environment.

## Included Demonstrations

### 1. Differential Power Analysis (DPA) on AES

`dpa_aes_demo.py` demonstrates how power consumption during AES encryption can reveal the secret key.

```bash
python dpa_aes_demo.py
```

Features:
- Simulates power traces based on the Hamming weight model
- Implements correlation analysis to recover the key
- Visualizes the correlation for all possible key bytes
- Extends the attack to all 16 bytes of the AES key

### 2. Simple Power Analysis (SPA) on ECC

`ecc_spa_demo.py` shows how different power consumption patterns in elliptic curve operations can reveal the private key.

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

Features:
- Simulates multiple ECC scalar multiplication algorithms:
  - Double-and-Add (standard, vulnerable implementation)
  - Montgomery Ladder (more resistant to SPA attacks)
  - Add-Subtract method with NAF representation
- Visual differentiation between doubling and addition operations
- Analysis of key recovery accuracy

### 3. Kleptographic RSA Demo

`klepto_rsa_demo.py` demonstrates a backdoored RSA implementation that generates seemingly secure keys that are actually vulnerable to factorization attacks.

```bash
python klepto_rsa_demo.py
```

Features:
- Generates RSA key pairs with deliberately close prime factors
- Simulates a covert backdoor in cryptographic implementation
- Demonstrates how to exploit such vulnerabilities

## Requirements

- Python 3.7+
- Required packages: 
  ```
  pip install numpy matplotlib cryptography sympy tqdm
  ```

## Educational Purpose

These demonstrations highlight the importance of implementing side-channel attack countermeasures in cryptographic systems. Real-world cryptographic implementations should incorporate appropriate countermeasures to protect against these attacks, such as:

- Constant-time operations
- Power and timing randomization
- Masking/blinding techniques
- Regular operation sequences

## References

1. Kocher, P., Jaffe, J., Jun, B. (1999). "Differential Power Analysis." Advances in Cryptology — CRYPTO' 99.
2. Brier, E., Joye, M. (2002). "Weierstraß Elliptic Curves and Side-Channel Attacks." Public Key Cryptography.
3. Young, A., Yung, M. (1996). "The Dark Side of Black-Box Cryptography, or: Should we trust Capstone?" Advances in Cryptology — CRYPTO '96.

## Disclaimer

These demonstrations are provided for educational purposes only. Use of these techniques against real systems without permission is illegal and unethical. The authors assume no liability for misuse of this information.