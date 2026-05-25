# QuantumChip AI

AI-powered quantum chip design tool. Type a chip description → get full quantum architecture.

## Run
```
streamlit run app.py
```

## Folder Structure
```
quantam/
├── app.py                  ← Main Streamlit app (entry point)
├── requirements.txt        ← Python dependencies
├── README.md
│
├── utils/                  ← Core logic modules
│   ├── __init__.py
│   ├── chip_engine.py      ← Parses prompts, generates chip specs
│   ├── quantum_circuit.py  ← Builds & runs Qiskit circuits
│   └── chip_layout.py      ← Draws fabrication-style chip layout
│
├── assets/
│   └── styles.css          ← Global CSS styles
│
├── components/             ← (reserved for future UI components)
└── pages/                  ← (reserved for future multi-page expansion)
```

## Example Prompts
- `Design a 4-qubit quantum processor`
- `8-qubit quantum AI accelerator`
- `16-qubit quantum cryptography chip`
- `2-qubit quantum communication chip`
- `32-qubit high performance quantum computer`
