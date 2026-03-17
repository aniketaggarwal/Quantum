from flask import Flask, jsonify, render_template
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

def generate_quantum_random():
    qc = QuantumCircuit(1, 1)
    
    # Put qubit in superposition
    qc.h(0)
    
    # Measure
    qc.measure(0, 0)
    
    simulator = AerSimulator()
    result = simulator.run(qc, shots=1).result()
    counts = result.get_counts()
    
    return list(counts.keys())[0]

@app.route("/random")
def random_number():
    result = generate_quantum_random()
    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)