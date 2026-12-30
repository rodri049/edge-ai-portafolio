# Edge AI & Procesamiento de Señales — Portafolio

Portafolio de proyectos prácticos enfocados en **Inteligencia Artificial aplicada a la electrónica industrial, instrumentación y sistemas embebidos**.

**Autor:** Rodrigo Damián Deblasis — Ingeniero Electrónico (Mendoza, Argentina)  
**Repositorio:** `rodri049/edge-ai-portafolio`

---

## Hoja de ruta y entregables

| Módulo | Enfoque | Entregable de portafolio | Estado |
| :--- | :--- | :--- | :---: |
| **Módulo 1** | Python, manejo de datos y procesamiento de señales | Analizador de señales industriales (lazo 4–20 mA, filtrado y métricas) | Completado |
| **Módulo 2** | Machine Learning aplicado a sensores | Predictor de fallas en equipos (mantenimiento predictivo) | Pendiente |
| **Módulo 3** | Deep Learning | Prototipo industrial (visión artificial o series de tiempo) | Pendiente |
| **Módulo 4** | Edge AI / TinyML | Nodo Edge AI con inferencia local sin depender de la nube | Pendiente |

---

## Estructura del repositorio

```text
edge-ai-portafolio/
├── modulo1/
│   └── modulo1_lazo420.ipynb   # Simulación 4–20 mA, ruido, filtrado, fallas y CSV
└── README.md
```

---

## Módulo 1 — Analizador de señal industrial (4–20 mA)

Notebook desarrollado en Python para simular, filtrar y analizar un lazo de corriente industrial 4–20 mA.

* **Archivo:** [`modulo1/modulo1_lazo420.ipynb`](./modulo1/modulo1_lazo420.ipynb)
* **Qué incluye:**
  * Generación de señal senoidal ideal (centrada en 12 mA, amplitud de 4 mA, 0.5 Hz, $f_s = 100\text{ Hz}$).
  * Inyección de ruido gaussiano y picos aislados (*outliers*) para simular interferencias en planta.
  * Filtrado por media móvil (`np.convolve`) y filtro de mediana (`scipy.signal.medfilt`), con comparación visual y numérica (RMSE y SNR en dB).
  * Cálculo de métricas estadísticas y de calidad: media, desviación estándar, RMS, RMSE y SNR (dB).
  * Escalado lineal de `4–20 mA` a `0–100 %` y detección básica de fallas (lazo abierto / sobrecorriente).
  * Guardado y lectura de registros desde archivos `.csv` con `pandas`.

### Ejecución rápida

El notebook puede abrirse y ejecutarse directamente en la nube usando el botón **Open in Colab** que aparece en la vista previa del archivo en GitHub.

---

## Tecnologías utilizadas

* **Lenguaje:** Python 3
* **Entorno:** Google Colab
* **Librerías (Módulo 1):** NumPy, Matplotlib, SciPy, Pandas *(próximamente Scikit-learn y frameworks de TinyML)*
