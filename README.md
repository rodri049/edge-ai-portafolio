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
│   ├── modulo1_lazo420.ipynb   # Simulación 4–20 mA, ruido, filtrado, fallas y CSV
│   ├── lazo420.py              # Módulo reutilizable: validación, escalado y diagnóstico
│   └── test_lazo420.py         # Suite de pruebas unitarias con pytest
└── README.md
```

---

## Módulo 1 — Analizador de señal industrial (4–20 mA)

Proyecto desarrollado en Python para simular, filtrar, validar y analizar un lazo de corriente industrial 4–20 mA con código modular y testeable.

* **Archivos:**
  * Notebook de análisis: [`modulo1/modulo1_lazo420.ipynb`](./modulo1/modulo1_lazo420.ipynb)
  * Módulo reutilizable: [`modulo1/lazo420.py`](./modulo1/lazo420.py)
  * Pruebas unitarias: [`modulo1/test_lazo420.py`](./modulo1/test_lazo420.py)
* **Qué incluye:**
  * Generación de señal senoidal ideal (centrada en 12 mA, amplitud de 4 mA, 0.5 Hz, $f_s = 100\text{ Hz}$).
  * Inyección de ruido gaussiano y picos aislados (*outliers*) para simular interferencias en planta.
  * Filtrado por media móvil (`np.convolve`) y filtro de mediana (`scipy.signal.medfilt`), con comparación visual y numérica (RMSE y SNR en dB).
  * Cálculo de métricas estadísticas y de calidad: media, desviación estándar, RMS, RMSE y SNR (dB).
  * Escalado lineal de `4–20 mA` a `0–100 %` y detección básica de fallas (lazo abierto / sobrecorriente).
  * Guardado y lectura de registros desde archivos `.csv` con `pandas`.
  * Código defensivo modularizado en `lazo420.py` (validación de tipos y rango físico con `TypeError`/`ValueError`, *type hints* y *docstrings*).
  * Suite de pruebas automatizadas con `pytest` (`test_lazo420.py`) que verifica valores nominales, clasificación de fallas y manejo de excepciones.

### Ejecución rápida

El notebook puede abrirse y ejecutarse directamente en la nube usando el botón **Open in Colab** que aparece en la vista previa del archivo en GitHub.

Para correr los tests unitarios desde la carpeta `modulo1/`:

```bash
pytest -v test_lazo420.py
```

---

## Tecnologías utilizadas

* **Lenguaje:** Python 3
* **Entorno:** Google Colab
* **Librerías (Módulo 1):** NumPy, Matplotlib, SciPy, Pandas, pytest *(próximamente Scikit-learn y frameworks de TinyML)*
