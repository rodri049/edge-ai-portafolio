# Edge AI & Procesamiento de Señales — Portafolio

Portafolio de proyectos prácticos enfocados en **Inteligencia Artificial aplicada a la electrónica industrial, instrumentación y sistemas embebidos**.

**Autor:** Rodrigo Damián Deblasis — Ingeniero Electrónico (Mendoza, Argentina)  
**Repositorio:** `rodri049/edge-ai-portafolio`

---

## Hoja de ruta y entregables

| Módulo | Enfoque | Entregable de portafolio | Estado |
| :--- | :--- | :--- | :---: |
| **Módulo 1** | Python, manejo de datos y procesamiento de señales | Analizador de señales industriales (lazo 4–20 mA, filtrado y métricas) | Completado |
| **Módulo 2** | Machine Learning aplicado a sensores | Predictor de fallas en equipos (mantenimiento predictivo) | Completado |
| **Módulo 3** | Deep Learning | Prototipo industrial (visión artificial o series de tiempo) | Pendiente |
| **Módulo 4** | Edge AI / TinyML | Nodo Edge AI con inferencia local sin depender de la nube | Pendiente |

---

## Estructura del repositorio

```text
edge-ai-portafolio/
├── .github/
│   └── workflows/
│       └── tests.yml                           # Ejecución automática de pytest (GitHub Actions)
├── modulo1/
│   ├── modulo1_lazo420.ipynb                   # Simulación 4–20 mA, ruido, filtrado, fallas y CSV
│   ├── lazo420.py                              # Módulo reutilizable: validación, escalado y diagnóstico
│   └── test_lazo420.py                         # Suite de pruebas unitarias con pytest
├── modulo2/
│   └── modulo2_mantenimiento_predictivo.ipynb  # Predictor de fallas con Scikit-learn y validación cruzada
└── README.md
```

---

## Módulo 1 — Analizador de señal industrial (4–20 mA)

Proyecto en Python para simular, filtrar, validar y analizar un lazo de corriente industrial 4–20 mA con código modular, validación defensiva y pruebas automatizadas.

* **Archivos:** [`modulo1/modulo1_lazo420.ipynb`](./modulo1/modulo1_lazo420.ipynb), [`modulo1/lazo420.py`](./modulo1/lazo420.py), [`modulo1/test_lazo420.py`](./modulo1/test_lazo420.py)
* **Qué incluye:** generación de señal senoidal ideal (12 mA ± 4 mA, 0.5 Hz, $f_s = 100\text{ Hz}$), ruido gaussiano y *outliers*, filtrado por media móvil y mediana, métricas (media, std, RMS, RMSE, SNR en dB), escalado 4–20 mA a 0–100 %, validación de entradas (`TypeError`/`ValueError`), pruebas con `pytest` y CI con GitHub Actions.

---

## Módulo 2 — Predictor de fallas en equipos (Mantenimiento Predictivo)

Clasificador binario (`OK` vs `FALLA`) desarrollado con Scikit-learn sobre un dataset sintético desbalanceado de 1.000 lecturas de un motor industrial (~8 % de fallas), midiendo temperatura (°C), vibración (mm/s RMS) y corriente (4–20 mA).

* **Archivo:** [`modulo2/modulo2_mantenimiento_predictivo.ipynb`](./modulo2/modulo2_mantenimiento_predictivo.ipynb)
* **Resultados en validación cruzada estratificada (5 folds, media ± desvío estándar):**

| Modelo | Precision | Recall | F1-score | Average Precision (AP) |
| :--- | :---: | :---: | :---: | :---: |
| **LogReg estándar** | 0.731 ± 0.261 | 0.438 ± 0.220 | 0.539 ± 0.256 | 0.673 ± 0.194 |
| **LogReg balanceado** | 0.317 ± 0.029 | 0.812 ± 0.163 | 0.452 ± 0.047 | 0.675 ± 0.194 |
| **RandomForest balanceado** | 0.506 ± 0.174 | 0.537 ± 0.219 | 0.514 ± 0.198 | 0.586 ± 0.204 |

* **Conclusión clave:** los modelos lineales (**Regresión Logística**) superaron a **Random Forest** en *average precision* y ofrecen una huella mínima ideal para inferencia futura en microcontroladores (Edge AI / TinyML).

---

## Tecnologías utilizadas

* **Lenguaje:** Python 3
* **Entorno:** Google Colab & GitHub Actions
* **Librerías:** NumPy, Matplotlib, SciPy, Pandas, Scikit-learn, pytest
