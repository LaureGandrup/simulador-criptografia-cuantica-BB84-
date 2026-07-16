import streamlit as st
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Configuración de página de Streamlit
st.set_page_config(page_title="Simulación QKD BB84", layout="wide")

st.title("🔐 Simulación de Criptografía Cuántica: Protocolo BB84")
st.markdown("""
Esta aplicación simula el protocolo de Distribución de Claves Cuánticas (QKD) **BB84**. 
Demuestra cómo **Alice** y **Bob** pueden generar una clave secreta compartida utilizando las propiedades de la mecánica cuántica, 
y cómo la presencia de una atacante (**Eve**) es detectada inevitablemente gracias al principio de incertidumbre de Heisenberg.
""")

# Parámetros en la barra lateral
st.sidebar.header("Parámetros de Simulación")
num_qubits = st.sidebar.slider("Número de Qubits a transmitir", min_value=10, max_value=200, value=50, step=10)
eve_present = st.sidebar.checkbox("👹 Activar a Eve (Ataque Man-in-the-Middle)", value=False)

if st.sidebar.button("🚀 Ejecutar Simulación", type="primary"):
    
    # ---------------------------------------------------------
    # FASE 1: ALICE PREPARA LOS QUBITS
    # ---------------------------------------------------------
    st.header("1. Fase de Alice (Emisora)")
    # Generar bits y bases aleatorias para Alice
    alice_bits = np.random.randint(2, size=num_qubits)
    alice_bases = np.random.randint(2, size=num_qubits) # 0: Rectilínea (+), 1: Diagonal (x)
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Bits de Alice (Secreto):**")
        st.info(f"{alice_bits[:20].tolist()} ...")
    with col2:
        st.write("**Bases de Alice (Secreto):**")
        st.info(f"{['+' if b==0 else 'x' for b in alice_bases[:20]]} ...")

    # Construir el circuito cuántico
    qc = QuantumCircuit(num_qubits, num_qubits)
    
    for i in range(num_qubits):
        # Codificar el bit
        if alice_bits[i] == 1:
            qc.x(i)
        # Codificar la base
        if alice_bases[i] == 1:
            qc.h(i)
            
    qc.barrier()

    # ---------------------------------------------------------
    # FASE 2: EVE INTERCEPTA (OPCIONAL)
    # ---------------------------------------------------------
    if eve_present:
        st.header("👹 2. Intercepción de Eve (Man-in-the-Middle activo)")
        st.error("¡Eve está espiando el canal cuántico! Ella no conoce las bases de Alice, así que adivinará.")
        eve_bases = np.random.randint(2, size=num_qubits)
        
        st.write("**Bases elegidas por Eve al azar:**")
        st.warning(f"{['+' if b==0 else 'x' for b in eve_bases[:20]]} ...")
        
        # Eve mide
        for i in range(num_qubits):
            if eve_bases[i] == 1:
                qc.h(i)
            qc.measure(i, i) # Eve colapsa el estado
            
            # (Opcional en la vida real, pero para la simulación Aer, el estado se colapsó. 
            # Re-aplicamos H si la base era 1 para enviar el estado colapsado en esa base a Bob)
            if eve_bases[i] == 1:
                qc.h(i)
                
        qc.barrier()
    else:
        eve_bases = []

    # ---------------------------------------------------------
    # FASE 3: BOB RECIBE Y MIDE
    # ---------------------------------------------------------
    st.header("3. Fase de Bob (Receptor)")
    bob_bases = np.random.randint(2, size=num_qubits)
    
    st.write("**Bases elegidas por Bob al azar:**")
    st.info(f"{['+' if b==0 else 'x' for b in bob_bases[:20]]} ...")
    
    # Bob mide
    for i in range(num_qubits):
        if bob_bases[i] == 1:
            qc.h(i)
        qc.measure(i, i)
        
    # Ejecutar simulación
    simulator = AerSimulator()
    result = simulator.run(qc, shots=1, memory=True).result()
    measured_bits_str = result.get_memory()[0]
    # Qiskit retorna los bits de derecha a izquierda (qubit 0 a la derecha), invertimos
    bob_bits = np.array([int(b) for b in measured_bits_str[::-1]])
    
    st.write("**Bits medidos por Bob:**")
    st.success(f"{bob_bits[:20].tolist()} ...")

    # ---------------------------------------------------------
    # FASE 4: SIFTING (CRIBA) - CANAL CLÁSICO PÚBLICO
    # ---------------------------------------------------------
    st.header("4. Fase de Sifting (Canal Público)")
    st.markdown("Alice y Bob comparan **solo sus bases** (no los bits) a través de un canal público tradicional.")
    
    sifted_alice = []
    sifted_bob = []
    matching_bases_indices = []
    
    for i in range(num_qubits):
        if alice_bases[i] == bob_bases[i]:
            matching_bases_indices.append(i)
            sifted_alice.append(int(alice_bits[i]))
            sifted_bob.append(int(bob_bits[i]))
            
    st.write(f"Se descartaron los bits con bases diferentes. Quedan **{len(matching_bases_indices)} bits** útiles.")
    
    col3, col4 = st.columns(2)
    with col3:
        st.write("**Clave cribada de Alice:**")
        st.info(f"{sifted_alice[:20]} ...")
    with col4:
        st.write("**Clave cribada de Bob:**")
        st.info(f"{sifted_bob[:20]} ...")

    # ---------------------------------------------------------
    # FASE 5: CÁLCULO DE ERROR (QBER)
    # ---------------------------------------------------------
    st.header("5. Verificación de Seguridad (QBER)")
    st.markdown("Alice y Bob sacrifican un porcentaje de su clave cribada para comparar los bits reales. Si el error es mayor al umbral, abortan.")
    
    errors = 0
    for a, b in zip(sifted_alice, sifted_bob):
        if a != b:
            errors += 1
            
    qber = (errors / len(sifted_alice)) * 100 if len(sifted_alice) > 0 else 0
    
    col_metric1, col_metric2 = st.columns(2)
    with col_metric1:
        st.metric(label="Errores detectados", value=f"{errors}")
    with col_metric2:
        if eve_present:
            st.metric(label="Tasa de Error (QBER)", value=f"{qber:.2f}%", delta="¡Peligro! > 11%", delta_color="inverse")
            st.error("🚨 **¡ALERTA DE SEGURIDAD!** La alta tasa de error (~25%) indica que el canal cuántico fue interceptado (probablemente por Eve). La clave no es segura y la transmisión se aborta.")
        else:
            st.metric(label="Tasa de Error (QBER)", value=f"{qber:.2f}%", delta="Seguro < 11%")
            st.success("✅ **¡CANAL SEGURO!** La tasa de error es 0%. Alice y Bob pueden usar la clave restante con total seguridad (Clave Simétrica Secreta generada exitosamente).")

    # ---------------------------------------------------------
    # EXTRA: VISUALIZACIÓN DEL CIRCUITO
    # ---------------------------------------------------------
    with st.expander("Ver Circuito Cuántico (Primeros 5 Qubits)"):
        st.markdown("Este es el diagrama del circuito cuántico de la simulación. Muestra las compuertas aplicadas a los primeros 5 qubits.")
        # Dibujamos solo un subcircuito pequeño para que no colapse la interfaz
        try:
            num_show = min(5, num_qubits)
            sub_qc = QuantumCircuit(num_show, num_show)
            # Replicar lógica solo para los primeros 5
            for i in range(num_show):
                if alice_bits[i] == 1: sub_qc.x(i)
                if alice_bases[i] == 1: sub_qc.h(i)
            sub_qc.barrier()
            if eve_present:
                for i in range(num_show):
                    if eve_bases[i] == 1: sub_qc.h(i)
                    sub_qc.measure(i, i)
                    if eve_bases[i] == 1: sub_qc.h(i)
                sub_qc.barrier()
            for i in range(num_show):
                if bob_bases[i] == 1: sub_qc.h(i)
                sub_qc.measure(i, i)
                
            fig = sub_qc.draw(output='mpl')
            st.pyplot(fig)
        except Exception as e:
            st.warning("No se pudo dibujar el circuito. Asegúrate de tener 'pylatexenc' instalado para mejores gráficos.")
            st.write(e)
