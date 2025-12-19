from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
import math
import os
import sympy

def generate_weak_rsa_key(bits=2048):
    
    print("Generating weak RSA key pair...")
    
    
    p_bits = bits // 2
    p = sympy.randprime(2**(p_bits-1), 2**p_bits)
    
    
    offset = 2 * math.isqrt(p)
    q = p + offset
    
    
    while not sympy.isprime(q):
        q += 2
    
    
    while p == q:
        q += 2
        while not sympy.isprime(q):
            q += 2
    
    
    n = p * q
    e = 65537
    phi = (p - 1) * (q - 1)
    
    
    d = pow(e, -1, phi)
    
    
    private_numbers = rsa.RSAPrivateNumbers(
        p=p,
        q=q,
        d=d,
        dmp1=d % (p - 1),
        dmq1=d % (q - 1),
        iqmp=pow(q, -1, p),
        public_numbers=rsa.RSAPublicNumbers(
            e=e,
            n=n
        )
    )
    
    
    private_key = private_numbers.private_key()
    
    
    public_key = private_key.public_key()
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    
    with open("public.pem", "wb") as f:
        f.write(public_pem)
    
    print("Weak RSA key pair generated.")
    print(f"Public key saved to public.pem (n={n}, e={e})")
    
    
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    
    with open(".secret_leak.pem", "wb") as f:
        f.write(private_pem)
    
    print("Private key secretly saved to .secret_leak.pem")
    
    return private_key, p, q

def exploit_weak_rsa(public_key_n, public_key_e, p, q):
    
    print("\nAttempting to exploit the weak key...")
    print(f"Public modulus n: {public_key_n}")
    
    
    sqrt_n = math.isqrt(public_key_n)
    print(f"Integer square root of n: {sqrt_n}")
    print(f"Prime p: {p}")
    print(f"Prime q: {q}")
    print(f"Difference between p and sqrt(n): {abs(p - sqrt_n)}")
    print(f"Difference between q and sqrt(n): {abs(q - sqrt_n)}")
    
    
    recovered_q = public_key_n // p
    print(f"Recovered q using n / p: {recovered_q}")
    
    if recovered_q == q:
        print("Successfully recovered q!")
        
        
        recovered_phi = (p - 1) * (recovered_q - 1)
        recovered_d = pow(public_key_e, -1, recovered_phi)
        
        print(f"Recovered private exponent d: {recovered_d}")
        
        
        recovered_private_numbers = rsa.RSAPrivateNumbers(
            p=p,
            q=recovered_q,
            d=recovered_d,
            dmp1=recovered_d % (p - 1),
            dmq1=recovered_d % (recovered_q - 1),
            iqmp=pow(recovered_q, -1, p),
            public_numbers=rsa.RSAPublicNumbers(
                e=public_key_e,
                n=public_key_n
            )
        )
        
        recovered_private_key = recovered_private_numbers.private_key()
        recovered_private_pem = recovered_private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        print("Successfully recovered the private key!")
        print(recovered_private_pem.decode())
    else:
        print("Failed to recover q.")

def demonstrate_close_prime_attack():
    
    print("\n--- Demonstrating the Close Prime Attack ---")
    print("This attack works even if we don't know either prime factor.")
    
    
    bits = 512
    private_key, _, _ = generate_weak_rsa_key(bits)
    
    
    public_key = private_key.public_key()
    public_numbers = public_key.public_numbers()
    n = public_numbers.n
    e = public_numbers.e
    
    print(f"Public modulus n: {n}")
    print(f"Public exponent e: {e}")
    
    
    sqrt_n = math.isqrt(n)
    print(f"Integer square root of n: {sqrt_n}")
    
    
    MAX_SEARCH = 10000
    factor_found = False
    
    print("Searching for prime factors close to sqrt(n)...")
    
    
    for i in range(MAX_SEARCH):
        candidate = sqrt_n + i
        if n % candidate == 0:
            p = candidate
            q = n // candidate
            factor_found = True
            break
    
    
    if not factor_found:
        for i in range(1, MAX_SEARCH):
            candidate = sqrt_n - i
            if n % candidate == 0:
                p = candidate
                q = n // candidate
                factor_found = True
                break
    
    if factor_found:
        print(f"Found prime factor p: {p}")
        print(f"Found prime factor q: {q}")
        print(f"Verifying: p * q = {p * q}")
        
        
        phi = (p - 1) * (q - 1)
        d = pow(e, -1, phi)
        
        print(f"Recovered private exponent d: {d}")
        
        
        recovered_private_numbers = rsa.RSAPrivateNumbers(
            p=p,
            q=q,
            d=d,
            dmp1=d % (p - 1),
            dmq1=d % (q - 1),
            iqmp=pow(q, -1, p),
            public_numbers=rsa.RSAPublicNumbers(
                e=e,
                n=n
            )
        )
        
        try:
            recovered_private_key = recovered_private_numbers.private_key()
            print("Successfully recovered the private key without knowing either prime initially!")
        except Exception as e:
            print(f"Error creating private key: {e}")
    else:
        print(f"Could not find factors after searching {MAX_SEARCH} candidates.")

def main():
    
    weak_key, p_prime, q_prime = generate_weak_rsa_key(1024)
    
    
    public_key = weak_key.public_key()
    public_numbers = public_key.public_numbers()
    n_val = public_numbers.n
    e_val = public_numbers.e
    
    
    exploit_weak_rsa(n_val, e_val, p_prime, q_prime)
    
    
    demonstrate_close_prime_attack()
    
    print("\n--- Security Implications ---")
    print("This demonstration shows why it's crucial to use secure random number generation")
    print("and proper prime selection in RSA key generation. Software or hardware with")
    print("kleptographic backdoors can create seemingly secure keys that are actually")
    print("vulnerable to factorization by the creator of the backdoor.")
    print("This is especially concerning in closed-source cryptographic implementations,")
    print("hardware security modules, or any black-box cryptographic system.")

if __name__ == "__main__":
    main()
