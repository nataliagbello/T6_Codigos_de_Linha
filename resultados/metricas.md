Parâmetros: Rb = 1000 bit/s, 16 amostras/bit (fs = 16000 Hz), A = 1 V, Welch com 64 bits/segmento (resolução 15.625 Hz), imagem 128x128 modo cinza, AMI e HDB3 com pulso NRZ.

| Fonte | Código | P(bit=1) | DC previsto (V) | DC medido (V) | Potência (W) | S(Rb)/pico (dB) | Raia em Rb (dB) | B90 teórica ideal (×Rb) | B90 teórica com Rn (×Rb) | B90 medida (×Rb) | Run máx. (bits) | Transições/bit | Erro de relógio tolerável (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aleatoria | NRZ-L | 0.500 | -0.001 | -0.001 | 1.000 | -40.9 | -22.1 | 0.83 | 0.83 | 0.83 | 18.0 | 0.50 | 2.778 |
| aleatoria | RZ | 0.500 | +0.250 | +0.250 | 0.250 | -0.9 | 16.4 | 1.46 | 1.46 | 1.46 | 18.5 | 1.00 | 2.703 |
| aleatoria | Manchester | 0.500 | +0.000 | +0.000 | 1.000 | -1.1 | 0.2 | 2.92 | 2.93 | 2.92 | 1.0 | 1.50 | 50.000 |
| aleatoria | AMI | 0.500 | +0.000 | +0.000 | 0.500 | -64.6 | -39.8 | 1.51 | 1.50 | 1.51 | 18.0 | 0.75 | 2.778 |
| aleatoria | HDB3 | 0.500 | +0.000 | +0.000 | 0.551 | -55.5 | -29.1 | 1.51 | 1.51 | 1.51 | 3.0 | 0.82 | 16.667 |
| imagem | NRZ-L | 0.738 | +0.477 | +0.477 | 1.000 | -50.3 | -12.7 | 0.67 | 0.37 | 0.37 | 22496.0 | 0.14 | 0.002 |
| imagem | RZ | 0.738 | +0.369 | +0.369 | 0.369 | -0.9 | 28.3 | 1.33 | 1.12 | 1.12 | 344.5 | 1.48 | 0.145 |
| imagem | Manchester | 0.738 | +0.000 | +0.000 | 1.000 | 0.0 | 22.3 | 2.92 | 3.00 | 3.01 | 1.0 | 1.86 | 50.000 |
| imagem | AMI | 0.738 | +0.000 | +0.000 | 0.738 | -82.9 | -41.1 | 1.51 | 1.52 | 1.52 | 344.0 | 0.81 | 0.145 |
| imagem | HDB3 | 0.738 | +0.000 | +0.000 | 0.828 | -76.4 | -35.7 | 1.51 | 1.53 | 1.53 | 3.0 | 0.93 | 16.667 |

- aleatoria / HDB3: substituições: 2163x 000V e 2248x B00V; violações alternam de sinal: sim
- imagem / HDB3: substituições: 256x 000V e 5724x B00V; violações alternam de sinal: sim
