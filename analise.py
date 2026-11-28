"""
Medidas feitas sobre a forma de onda simulada.

- DEP estimada por Welch
- nível DC
- conteúdo espectral na frequência de símbolo (f = Rb)
- largura de banda que contém 90% da potência
- maior sequência sem transições (run length) e densidade de transições

"""

import numpy as np
from scipy.signal import welch


def dep_welch(x, fs, sps, bits_por_segmento=64):
    """
    DEP unilateral (W/Hz) pelo método de Welch.

    """
    nperseg = bits_por_segmento * sps
    f, P = welch(x, fs=fs, window='hann', nperseg=nperseg, noverlap=nperseg // 2, detrend=False, return_onesided=True, scaling='density')
    return f, P


def nivel_dc(x):
    return float(np.mean(x))


def potencia_media(x):
    return float(np.mean(x ** 2))


def banda_fracao(f, P, fracao=0.90, potencia_dc=0.0):
    """
    Menor frequência B tal que a potência entre 0 e B é fracao do total.

    """
    df = f[1] - f[0]
    acumulada = potencia_dc + np.cumsum(P) * df
    acumulada /= acumulada[-1]
    return float(np.interp(fracao, acumulada, f + df / 2))


def conteudo_em_rb(f, P, Rb):
    """
    Conteúdo espectral em f = Rb.
    Compara a DEP em f = Rb com o pico (nulo?) e com a vizinhança (raia?).

    """
    s_rb = np.interp(Rb, f, P)
    rel_pico_db = 10 * np.log10(s_rb / P.max() + 1e-300)
    viz = (np.abs(f - Rb) > 2 * (f[1] - f[0])) & (np.abs(f - Rb) < 0.2 * Rb)
    raia_db = 10 * np.log10(s_rb / (np.median(P[viz]) + 1e-300) + 1e-300)
    return float(rel_pico_db), float(raia_db)


def run_length(x, sps):
    """
    Maior trecho SEM TRANSIÇÃO da forma de onda, em períodos de bit.
    Olha a forma de onda amostrada e não os bits.

    Devolve a densidade de transições - transições por bit.
    """
    mudancas = np.flatnonzero(np.diff(x) != 0)
    if len(mudancas) == 0:
        return len(x) / sps, 0.0
    limites = np.r_[-1, mudancas, len(x) - 1]
    trechos = np.diff(limites)
    return float(trechos.max() / sps), float(len(mudancas) / (len(x) / sps))


def erro_relogio_toleravel(run_max_bits):
    """
    Relação entre run length e recuperação do relógio.

    """
    return 1.0 / (2.0 * run_max_bits)
