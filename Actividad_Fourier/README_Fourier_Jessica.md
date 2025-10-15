
# 🌐 Simulación y análisis de señales con la Transformada de Fourier  
**Autora:** Jessica Enríquez  
**Materia:** Señales y Sistemas  
**Institución:** Universidad Ciudadana de Nuevo León  
**Fecha:** Octubre 2025  

---

## 🎯 Objetivo del proyecto
El propósito de esta práctica es **analizar señales en el dominio del tiempo y de la frecuencia** utilizando la **Transformada de Fourier**.  
A través del lenguaje **Python** y las librerías **NumPy**, **SciPy** y **Matplotlib**, se simulan tres señales elementales (senoidal, escalón y pulso rectangular) y se estudia su comportamiento espectral.  

El proyecto también demuestra las **propiedades fundamentales de la Transformada de Fourier**:
- Linealidad  
- Desplazamiento en el tiempo  
- Escalamiento en frecuencia  

---

## ⚙️ Herramientas utilizadas
- **Lenguaje:** Python 3.13  
- **Librerías:**  
  - `NumPy` → cálculo numérico y FFT  
  - `SciPy` → análisis y señales  
  - `Matplotlib` → visualización de resultados  
- **Entorno de desarrollo:** Visual Studio Code  
- **Sistema operativo:** Windows 10  

---

## 📁 Estructura del proyecto
```
Actividad_Fourier/
│
├── fourier_simulacion.py        # Código principal con las simulaciones y FFT
├── Actividad_Fourier_Jessica.docx  # Informe final en Word con gráficas y conclusiones
├── presentacion_outline.md      # Guion de la presentación en PowerPoint
├── README.md                    # Este archivo (descripción del proyecto)
└── fourier_outputs/             # Carpeta con los resultados (gráficas generadas)
    ├── tiempo_senales.png
    ├── fft_mag_senoidal.png
    ├── fft_phase_senoidal.png
    ├── fft_mag_escalon.png
    ├── fft_phase_escalon.png
    ├── fft_mag_pulso.png
    ├── fft_phase_pulso.png
    ├── desplazamiento_fase_comparacion.png
    ├── escalamiento_frecuencia_comparacion.png
    └── senoidal_tiempo_vs_frecuencia.png
```

---

## 🧠 Descripción del código
El archivo `fourier_simulacion.py` genera y analiza tres tipos de señales:

1. **Senoidal (f₀ = 50 Hz)**  
   - Base para verificar el comportamiento armónico.  
   - Su espectro muestra picos en ±50 Hz.

2. **Escalón unitario desplazado (t₀ = 0.2 s)**  
   - Ilustra cómo las señales discontinuas concentran energía en bajas frecuencias.

3. **Pulso rectangular (ancho = 0.1 s)**  
   - Permite observar la relación entre duración temporal y ancho de banda.

Para cada señal se calcula su **Transformada de Fourier** usando:
```python
np.fft.fft()
np.fft.fftshift()
```

El script también verifica:
- **Linealidad:** combinación de señales cumple la propiedad (MSE ≈ 0).  
- **Desplazamiento temporal:** cambio en la fase del espectro.  
- **Escalamiento:** compresión temporal → expansión espectral.

---

## 🧩 Cómo ejecutar el proyecto
1. Instalar las librerías necesarias:
   ```bash
   pip install numpy scipy matplotlib
   ```
2. Clonar o descargar el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/Transformada_Fourier_Jessica.git
   cd Transformada_Fourier_Jessica
   ```
3. Ejecutar el código:
   ```bash
   python fourier_simulacion.py
   ```
4. Ver las gráficas generadas en la carpeta `fourier_outputs`.

---

## 📊 Resultados esperados
El script genera un conjunto de **gráficas .png** que muestran las señales y su espectro de frecuencia:

- Señales en el tiempo (`tiempo_senales.png`)  
- Espectros de magnitud y fase (`fft_mag_*`, `fft_phase_*`)  
- Propiedades verificadas (`desplazamiento_fase_comparacion.png`, `escalamiento_frecuencia_comparacion.png`)  

Estas gráficas permiten interpretar:
- La distribución de energía en cada frecuencia.  
- Cómo los cambios en tiempo afectan el dominio espectral.  
- La relación inversa entre duración temporal y ancho de banda.

---

## 🧾 Conclusiones
- La **Transformada de Fourier** es una herramienta esencial para comprender el comportamiento de señales complejas.  
- Las propiedades de **linealidad**, **desplazamiento** y **escalamiento** se verificaron con precisión mediante simulaciones numéricas.  
- Se comprobó que las señales de **menor duración** generan espectros más anchos, mientras que las **constantes (como el escalón)** concentran energía en bajas frecuencias.  
- Este análisis es fundamental en áreas como **procesamiento de audio, telecomunicaciones e ingeniería electrónica**.

---

## 📚 Referencias (formato APA)
- Álvarez, J. A., & García, F. (2018). *Procesamiento digital de señales: Fundamentos y aplicaciones en ingeniería*. UNAM.  
- López, C. R. (2015). *Análisis de señales y sistemas lineales*. Alfaomega, México.  
- Cruz, M. E. (2019). *Transformada de Fourier y sus aplicaciones en la ingeniería eléctrica y electrónica*. Editorial UDG.  
- Romero, P. (2020). *Fundamentos de telecomunicaciones y análisis espectral*. Universidad Politécnica de Madrid.  
- Martínez, J., & Pérez, L. (2017). *Aplicaciones de la transformada de Fourier en procesamiento de audio y comunicaciones*. Universidad Nacional de Colombia.  

---
