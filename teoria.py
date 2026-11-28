"""
DEPs teóricas (bilaterais, em W/Hz).

"""

import numpy as np


# =============================================================================
# 1) Formato do pulso: |P(f)|^2
# =============================================================================

def P2_retangular(f, Tb, largura=1.0, sps=None):
    """|P(f)|^2 do pulso retangular de duração largura*Tb"""

    f = np.asarray(f, dtype=float)
    if sps is None:                                   # pulso contínuo
        tau = largura * Tb
        return (tau * np.sinc(f * tau)) ** 2
    Ts = Tb / sps                                     # pulso amostrado
    m = int(round(largura * sps))
    num = np.sin(np.pi * f * m * Ts)
    den = np.sin(np.pi * f * Ts)
    with np.errstate(divide='ignore', invalid='ignore'):
        P = np.where(np.abs(den) < 1e-12, m * Ts, Ts * num / den)
    return P ** 2


def P2_pulso_amostrado(f, pulso, Ts):
    """Qualquer pulso amostrado"""
    f = np.asarray(f, dtype=float)
    n = np.arange(len(pulso))
    P = Ts * np.exp(-2j * np.pi * np.outer(f, n) * Ts) @ np.asarray(pulso, dtype=float)
    return np.abs(P) ** 2



# =============================================================================
# 2) DEPs teóricas (bits independentes
# =============================================================================

def dep_nrz_polar(f, A, Tb, p1=0.5, sps=None):
    """NRZ-L (p1 = 0,5 -> A^2 Tb sinc^2(f Tb)."""

    s2 = 4 * p1 * (1 - p1) * A ** 2                   # variância dos símbolos
    cont = s2 / Tb * P2_retangular(f, Tb, 1.0, sps)
    potencia_raia_dc = (A * (2 * p1 - 1)) ** 2        # média ao quadrado
    return cont, potencia_raia_dc


def dep_rz_unipolar(f, A, Tb, p1=0.5, sps=None):
    """RZ unipolar (meio bit) (p1 = 0,5 -> A^2 Tb/16 sinc^2(f Tb/2))."""
    
    f = np.asarray(f, dtype=float)
    s2 = A ** 2 * p1 * (1 - p1)                       # variância dos símbolos
    m = A * p1                                        # média dos símbolos
    cont = s2 / Tb * P2_retangular(f, Tb, 0.5, sps)
    fk = np.arange(0, int(np.max(f) * Tb) + 1) / Tb   
    pk = m ** 2 * P2_retangular(fk, Tb, 0.5, sps) / Tb ** 2
    return cont, [(float(a), float(b)) for a, b in zip(fk, pk)]


def dep_manchester(f, A, Tb, sps=None):
    """Manchester (A^2 Tb sinc^2(f Tb/2) sen^2(pi f Tb/2))."""

    f = np.asarray(f, dtype=float)
    if sps is None:                                   # pulso contínuo
        P2 = Tb ** 2 * np.sinc(f * Tb / 2) ** 2 * np.sin(np.pi * f * Tb / 2) ** 2
    else:                                             # pulso amostrado
        meio = sps // 2
        pulso = np.r_[np.ones(meio), -np.ones(sps - meio)]
        P2 = P2_pulso_amostrado(f, pulso, Tb / sps)
    return (A ** 2 / Tb) * P2


def dep_ami(f, A, Tb, largura=1.0, sps=None):
    """AMI (e aproximação do HDB3)  ((A^2/Tb) |P(f)|^2 sen^2(pi f Tb))."""

    return (A ** 2 / Tb) * P2_retangular(f, Tb, largura, sps) * np.sin(np.pi * f * Tb) ** 2


# =============================================================================
# 3) DEP com os R_n medidos 
# =============================================================================

def autocovariancia(simb, max_lag):
    """C_n = E[(a_k - m)(a_{k+n} - m)], n = 0..max_lag."""

    c = np.asarray(simb, dtype=float) - np.mean(simb)
    n = len(c)
    nfft = 1 << int(np.ceil(np.log2(2 * n)))         # FFT com zeros
    X = np.fft.rfft(c, nfft)
    acf = np.fft.irfft(np.abs(X) ** 2, nfft)[:max_lag + 1] / n
    return acf


def dep_pelos_Rn(f, simb, Tb, pulso, max_lag=64):
    """DEP com os R_n MEDIDOS; devolve parte contínua e raias."""

    Ts = Tb / len(pulso)
    C = autocovariancia(simb, max_lag)
    n = np.arange(1, max_lag + 1)
    w = 1 - n / (max_lag + 1)                         # janela triangular (Bartlett)
    f = np.asarray(f, dtype=float)
    Sx = C[0] + 2 * np.cos(2 * np.pi * np.outer(f, n) * Tb) @ (w * C[1:])
    cont = P2_pulso_amostrado(f, pulso, Ts) * Sx / Tb
    m = float(np.mean(simb))
    fk = np.arange(0, int(f.max() * Tb) + 1) / Tb     
    pk = m ** 2 * P2_pulso_amostrado(fk, pulso, Ts) / Tb ** 2
    raias = [(float(a), float(b)) for a, b in zip(fk, pk)]
    return cont, raias