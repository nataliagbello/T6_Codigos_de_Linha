"""
Demonstração do HDB3: substituições 000V / B00V e alternância das violações.

"""

import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import codigos

BITS = '11000011000000001'          


def ami(bits):
    """AMI simples, só para comparar com o HDB3 na figura."""
    s, ultimo = np.zeros(len(bits)), -1
    for i, b in enumerate(bits):
        if b:
            ultimo = -ultimo
            s[i] = ultimo
    return s


def main():
    texto = BITS
    bits = np.array([int(c) for c in texto])
    simb, info = codigos.hdb3(bits, retornar_info=True)

    # Resultado no terminal
    print('bits :', ' '.join(texto))
    print('HDB3 :', ' '.join({1: '+', -1: '-', 0: '0'}[int(v)] for v in simb))
    for pos, padrao, v in info['substituicoes']:
        print(f'  bit {pos}: {padrao}  (V = {"+" if v > 0 else "-"})')
    sv = info['sinais_violacoes']
    print('Violações alternam?', bool(np.all(np.diff(sv) != 0)))
    print('Decodifica de volta?', np.array_equal(codigos.decodificar_hdb3(simb), bits))

    # Figura: AMI em cima, HDB3 embaixo
    n = len(bits)
    fig, axs = plt.subplots(2, 1, figsize=(10, 4), sharex=True)
    for ax, s, nome in [(axs[0], ami(bits), 'AMI'), (axs[1], simb, 'HDB3')]:
        ax.step(range(n + 1), np.r_[s, s[-1]], where='post', lw=2)
        ax.set_ylim(-1.7, 1.7)
        ax.set_ylabel(nome)
        ax.grid(axis='x', alpha=0.4)
    for k in range(n):
        axs[0].text(k + 0.5, 1.3, texto[k], ha='center')               # bits em cima
        if info['marca'][k] in ('B', 'V'):                             # B e V embaixo
            axs[1].text(k + 0.5, -1.5 if simb[k] > 0 else 1.3, info['marca'][k],
                        ha='center', color='red', weight='bold')
    axs[1].set_xlabel('tempo (em bits)')
    fig.tight_layout()
    os.makedirs('resultados', exist_ok=True)
    fig.savefig('resultados/hdb3_regras.png', dpi=150)
    print('Figura salva em resultados/hdb3_regras.png')


if __name__ == '__main__':
    main()
