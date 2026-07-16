# 🔐 Simulación Práctica de Criptografía Cuántica (Protocolo BB84)

Este proyecto es una simulación visual e interactiva del protocolo de **Distribución de Claves Cuánticas (QKD) BB84**, desarrollado como presentación práctica para la materia de Seguridad en Sistemas.

El objetivo principal es demostrar cómo la física cuántica ofrece una capa de seguridad inquebrantable frente a atacantes externos (Man-in-the-Middle). A diferencia de la criptografía clásica (ej. RSA), donde la intercepción de red es invisible, en la criptografía cuántica el **Principio de Incertidumbre de Heisenberg** garantiza que cualquier intento de medición externa altere el estado cuántico de los fotones. Esta alteración introduce errores inevitables en la transmisión, permitiendo a los usuarios legítimos (Alice y Bob) detectar al atacante (Eve) y descartar la clave comprometida.

## 🛠️ Tecnologías y Librerías Utilizadas

*   **Python**: Lenguaje principal de desarrollo.
*   **Qiskit**: Framework open-source de IBM para la computación cuántica. Se utiliza para generar los circuitos cuánticos, codificar los qubits con compuertas `H` y `X`, y realizar la simulación de la medición.
*   **Streamlit**: Framework para el desarrollo de la interfaz web interactiva. Permite visualizar los resultados de la simulación en tiempo real (sliders, botones, alertas).
*   **NumPy**: Utilizado para la generación pseudoaleatoria de bits y selección de bases de medición.
*   **Matplotlib**: Motor de renderizado para dibujar el diagrama visual del circuito cuántico de Qiskit.

## 🚀 Requisitos Previos

Asegúrate de tener instalado **Python 3.8 o superior** en tu equipo. Durante la instalación en Windows, es indispensable marcar la opción **"Add Python to PATH"**.

## 💻 Instalación y Uso Local

Sigue estos pasos para levantar el entorno de simulación en tu máquina local:

### 1. Clonar el repositorio y acceder a la carpeta
(Si estás utilizando git)
```bash
git clone <URL_DEL_REPOSITORIO>
cd Proyecto-Criptografia_Cuantica
```

### 2. Crear un entorno virtual
Se recomienda utilizar un entorno virtual para aislar las dependencias del sistema:
```bash
python -m venv .venv
```

### 3. Activar el entorno virtual e instalar dependencias
**En Windows (PowerShell/CMD):**
```powershell
.\.venv\Scripts\activate
pip install -r requirements.txt
```

**En Linux/Mac:**
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Levantar el servicio web
Para iniciar la simulación, ejecuta el siguiente comando en la misma terminal:
```bash
streamlit run app.py
```
Esto encenderá un servidor local y abrirá automáticamente una pestaña en tu navegador web. Si no se abre automáticamente, puedes ingresar manualmente a la dirección: `http://localhost:8501`

### 5. Detener el servicio web
Cuando hayas finalizado tu presentación y desees apagar la simulación, simplemente vuelve a la consola/terminal donde ejecutaste el comando anterior y presiona la combinación de teclas:
`Ctrl + C`

---
*Desarrollado para el proyecto de Seguridad en Sistemas.*
