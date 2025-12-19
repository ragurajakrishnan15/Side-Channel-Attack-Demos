import cirq
import numpy as np
import sympy
import math
import fractions
import random
from typing import Optional, Union, Sequence, Callable
from cryptography.hazmat.primitives.asymmetric import rsa


class ModularExp(cirq.ArithmeticGate):
    """Quantum modular exponentiation for Shor's algorithm.
    
    This gate computes: |y⟩|e⟩ → |y * x^e mod n⟩|e⟩
    where x is the base and n is the modulus.
    """
    def __init__(
        self,
        target: Sequence[int],
        exponent: Union[int, Sequence[int]],
        base: int,
        modulus: int
    ) -> None:
        if len(target) < modulus.bit_length():
            raise ValueError(
                f'Register with {len(target)} qubits is too small for modulus {modulus}'
            )
        self.target = target
        self.exponent = exponent
        self.base = base
        self.modulus = modulus
        
    def registers(self) -> Sequence[Union[int, Sequence[int]]]:
        return self.target, self.exponent, self.base, self.modulus
    
    def with_registers(
        self, *new_registers: Union[int, Sequence[int]]
    ) -> 'ModularExp':
        if len(new_registers) != 4:
            raise ValueError(
                f'Expected 4 registers (target, exponent, base, modulus), but got {len(new_registers)}'
            )
        target, exponent, base, modulus = new_registers
        return ModularExp(target, exponent, base, modulus)
    
    def apply(self, *register_values: int) -> int:
        """Applies modular exponentiation to the registers."""
        assert len(register_values) == 4
        target, exponent, base, modulus = register_values
        if target >= modulus:
            return target
        return (target * pow(base, exponent, modulus)) % modulus
    
    def _circuit_diagram_info_(self, args: cirq.CircuitDiagramInfoArgs):
        wire_symbols = [f't{i}' for i in range(len(self.target))]
        e_str = str(self.exponent)
        if isinstance(self.exponent, Sequence):
            e_str = 'e'
        wire_symbols += [f'e{i}' for i in range(len(self.exponent))]
        wire_symbols[0] = f'ModExp(t*{self.base}**{e_str} % {self.modulus})'
        return cirq.CircuitDiagramInfo(wire_symbols=tuple(wire_symbols))


def make_order_finding_circuit(x: int, n: int) -> cirq.Circuit:
    """Creates quantum circuit for finding the order of x modulo n."""
    L = n.bit_length()
    target = cirq.LineQubit.range(L)
    exponent = cirq.LineQubit.range(L, 3 * L + 3)
    
    mod_exp = ModularExp([2] * L, [2] * (2 * L + 3), x, n)
    
    return cirq.Circuit(
        cirq.X(target[L - 1]),
        cirq.H.on_each(*exponent),
        mod_exp.on(*target, *exponent),
        cirq.qft(*exponent, inverse=True),
        cirq.measure(*exponent, key='exponent'),
    )


def process_measurement(result: cirq.Result, x: int, n: int) -> Optional[int]:
    """Processes the output of the order finding circuit to determine r."""
    exponent_as_integer = result.data["exponent"][0]
    exponent_num_bits = result.measurements["exponent"].shape[1]
    eigenphase = float(exponent_as_integer / 2**exponent_num_bits)
    
    f = fractions.Fraction.from_float(eigenphase).limit_denominator(n)
    
    if f.numerator == 0:
        return None
    
    r = f.denominator
    if pow(x, r, n) != 1:
        return None
    
    return r


def classical_order_finder(x: int, n: int) -> Optional[int]:
    """Computes smallest positive r such that x^r mod n == 1 (classical method)."""
    if x < 2 or x >= n or math.gcd(x, n) > 1:
        raise ValueError(f"Invalid x={x} for modulus n={n}.")
    
    r, y = 1, x
    while y != 1:
        y = (x * y) % n
        r += 1
    
    return r


def quantum_order_finder(x: int, n: int) -> Optional[int]:
    """Computes smallest positive r such that x^r mod n == 1 (quantum method)."""
    if x < 2 or n <= x or math.gcd(x, n) > 1:
        raise ValueError(f'Invalid x={x} for modulus n={n}.')
    
    circuit = make_order_finding_circuit(x, n)
    
    measurement = cirq.sample(circuit)
    
    return process_measurement(measurement, x, n)


def find_factor(
    n: int,
    order_finder: Callable[[int, int], Optional[int]] = quantum_order_finder,
    max_attempts: int = 30
) -> Optional[int]:
    """Finds a non-trivial factor of n using order finding (Shor's algorithm)."""
    if sympy.isprime(n):
        print("n is prime!")
        return None
    
    if n % 2 == 0:
        return 2
    
    for _ in range(max_attempts):
        x = random.randint(2, n - 1)
        
        c = math.gcd(x, n)
        if 1 < c < n:
            return c
        
        try:
            r = order_finder(x, n)
        except Exception as e:
            print(f"Order finder failed: {e}")
            continue
        
        if r is None:
            continue
        
        if r % 2 != 0:
            continue
        
        y = pow(x, r // 2, n)
        if y == n - 1:
            continue
            
        c = math.gcd(y - 1, n)
        if 1 < c < n:
            return c
        
        c = math.gcd(y + 1, n)
        if 1 < c < n:
            return c
    
    print(f"Failed to find a non-trivial factor in {max_attempts} attempts.")
    return None


def main():
    print("\n🔐 Simulating RSA Key Generation...")
    key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=1024
    )
    
    n = key.public_key().public_numbers().n
    e = key.public_key().public_numbers().e
    
    print(f"Public Key (n): {n}")
    print(f"Public Exponent (e): {e}")
    
    print("\n🚀 Running Shor's Algorithm to factor a small integer (15)...")
    N = 15
    result = find_factor(N, order_finder=classical_order_finder)
    
    if result:
        factor1 = result
        factor2 = N // result
        print(f"\n🔓 Factors of {N} found: {factor1} × {factor2} = {factor1 * factor2}")
    else:
        print(f"\n❌ Failed to factor {N}")
    
    print("\n💡 Concept: If we could run Shor's Algorithm on large N (like above RSA n),")
    print("   then we could factor it and break RSA by recovering the private key.")
    
    print("\n--- Illustrating RSA Key Recovery (for a Small Key) ---")
    print("Let's illustrate the key recovery process with a small RSA key pair.")
    
    p_small = 11
    q_small = 13
    n_small = p_small * q_small
    phi_n_small = (p_small - 1) * (q_small - 1)
    
    e_small = 17
    
    print(f"\nSmall RSA Key Illustration:")
    print(f"  Prime factors (p, q): ({p_small}, {q_small})")
    print(f"  Modulus (N): {n_small}")
    print(f"  Public exponent (e): {e_small}")
    print(f"  Euler's totient (phi(N)): {phi_n_small}")
    
    try:
        d_small = pow(e_small, -1, phi_n_small)
        print(f"  Calculated private exponent (d): {d_small}")
    
    except ValueError:
        print(f"  Could not calculate modular inverse for e={e_small} and phi(N)={phi_n_small}.")
        print("  e and phi(N) must be coprime.")
    
    print("\n--- Current Quantum Hardware Limitations ---")
    print("While Shor's algorithm is theoretically powerful, factoring large numbers like")
    print("the 512-bit RSA modulus generated above is not yet possible with current")
    print("quantum computers. Factoring an N-bit number requires a quantum computer")
    print("with roughly 2N qubits and the ability to maintain quantum coherence for")
    print("a significant number of operations.")
    
    print("\n✅ Quantum computers with enough qubits would make RSA obsolete.")
    print("   That's why we need Post-Quantum Cryptography (PQC).")


if __name__ == "__main__":
    main()
