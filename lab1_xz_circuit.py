from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# 1. Initialize the Circuit
# 1 Qubit (our coin) and 1 Classical Bit (to record the measurement)
qc = QuantumCircuit(1, 1)

# 2. Apply the Gates
qc.x(0)  # Flips |0> to |1>
qc.z(0)  # Flips the phase to -|1>

# 3. Measure the Result
# Measure Qubit 0 and store the result in Classical Bit 0
qc.measure(0, 0)

# 4. Run the Simulation
print("Booting up the Aer Simulator...")
simulator = AerSimulator()

# We run it 1,000 times to test the probabilities
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

# 5. Display the Output
print("\n--- Simulation Results ---")
print(f"Counts: {counts}")

# 6. Visualize the Circuit in the terminal
print("\n--- Circuit Diagram ---")
print(qc.draw('text'))

"""
OUTPUT FOR GITHUB RECORDS:
--- Simulation Results ---
Counts: {'1': 1000}

--- Circuit Diagram ---
     ┌───┐┌───┐┌─┐
  q: ┤ X ├┤ Z ├┤M├
     └───┘└───┘└╥┘
c: 1/═══════════╩═
                0 
"""
