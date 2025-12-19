import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import io

# ---------------------------------------------
# SPA Attack Logic
# ---------------------------------------------
def run_spa():
    x = np.linspace(0, 2*np.pi, 100)
    y = np.abs(np.sin(x) + np.random.normal(0, 0.1, size=len(x)))
    recovered_key = "0x5A3F"
    return x, y, recovered_key

# ---------------------------------------------
# DPA Attack Logic
# ---------------------------------------------
def run_dpa():
    x = np.linspace(0, 1, 200)
    trace = np.random.rand(200) * np.exp(-5 * x)
    recovered_key = "0xABCD"
    return trace, recovered_key

# ---------------------------------------------
# Quantum RSA Attack Logic
# ---------------------------------------------
def run_quantum_rsa():
    factors = [3, 17]  # Example factors for 51
    fig, ax = plt.subplots()
    ax.set_title("Quantum Circuit Placeholder")
    ax.plot([0, 1, 2], [1, 2, 0])
    ax.set_xlabel("Quantum Gates")
    ax.set_ylabel("Qubit State")
    return factors, fig

# ---------------------------------------------
# Kleptographic RSA Attack Logic
# ---------------------------------------------
def run_klepto_rsa():
    injected_key = "0xFADE"
    trapdoor_info = "Trapdoor bits successfully extracted using backdoor logic."
    return injected_key, trapdoor_info

# ---------------------------------------------
# Streamlit App UI
# ---------------------------------------------
st.title("🔐 Cryptographic Side-Channel Attack Simulator")

# Attack selection
tab = st.selectbox("Select Attack Type", [
    "Differential Power Analysis (DPA)",
    "Simple Power Analysis (SPA)",
    "Quantum RSA Attack",
    "Kleptographic RSA"
])

# ------------------------
# DPA
# ------------------------
if tab == "Differential Power Analysis (DPA)":
    st.header("💥 DPA Simulation")
    if st.button("Run DPA Attack"):
        trace, key = run_dpa()

        st.subheader("Power Trace")
        st.line_chart(trace)

        st.subheader("Recovered Key")
        st.code(key, language='text')

        st.success("DPA Attack simulation completed.")

# ------------------------
# SPA
# ------------------------
elif tab == "Simple Power Analysis (SPA)":
    st.header("🔍 SPA Simulation")
    if st.button("Run SPA Attack"):
        x, power_trace, recovered_key = run_spa()

        st.subheader("Power Trace")
        st.line_chart(power_trace)

        st.subheader("Recovered Key")
        st.code(recovered_key, language='text')

        st.success("SPA Attack simulation completed.")

# ------------------------
# Quantum RSA
# ------------------------
elif tab == "Quantum RSA Attack":
    st.header("⚛️ Quantum RSA (Shor’s Algorithm)")
    if st.button("Run Quantum Attack"):
        factors, fig = run_quantum_rsa()

        st.subheader("Factors Found")
        st.write(f"Factors of N: {factors[0]} × {factors[1]}")

        st.subheader("Quantum Circuit (Simulated)")
        st.pyplot(fig)

        st.success("Quantum RSA attack completed.")

# ------------------------
# Kleptographic RSA
# ------------------------
elif tab == "Kleptographic RSA":
    st.header("🕵️ Kleptographic Attack")
    if st.button("Run Kleptographic RSA"):
        injected_key, trapdoor_info = run_klepto_rsa()

        st.subheader("Injected Key")
        st.code(injected_key)

        st.subheader("Trapdoor Extraction Info")
        st.write(trapdoor_info)

        st.success("Kleptographic RSA completed.")
