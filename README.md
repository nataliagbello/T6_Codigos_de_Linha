# T6 – Códigos de linha: DEP, DC e sincronismo

Comunicações I – Prof. André Noll Barreto

Grupo: Ana Carolina Castro Carvalho (RZ, Manchester e AMI) e Natália Guimarães Bello Souza (NRZ-L e HDB3)

Simulação em Python dos códigos de linha **NRZ-L, RZ, Manchester, AMI e HDB3**, aplicados a bits aleatórios (controle) e a bits gerados a partir de uma imagem.

## Como rodar

Requer Python 3.10 ou mais novo. Rode os comandos dentro da pasta do projeto.

```bash
pip install -r requirements.txt
python testes.py          # confere se está tudo certo (poucos segundos)
python demo_hdb3.py       # regras 000V/B00V com a sequência BITS
python simular.py         # simulação completa dos 5 códigos
```

Figuras e a tabela de métricas (`metricas.md`) vão para a pasta `resultados/`.

Para usar uma imagem sua, coloque o arquivo na pasta do projeto e, em `simular.py`, troque `IMAGEM = None` por `IMAGEM = 'minha_foto.jpg'`.

## Arquivos gerados em `resultados/`

| Arquivo | Conteúdo |
| --- | --- |
| `dep_<código>_aleatoria.png` | DEP do código com bits aleatórios: simulada (Welch) × teórica × teórica com R_n medidos |
| `dep_<código>_imagem.png` | o mesmo, com os bits da imagem |
| `formas_de_onda.png` | a mesma sequência de bits (`BITS_EXEMPLO`) nos 5 códigos, com B e V marcados no HDB3 |
| `imagem_usada.png` | imagem que gerou os bits |
| `hdb3_regras.png` | AMI × HDB3 para a sequência `BITS` do `demo_hdb3.py` |
| `metricas.md` | tabela com DC, potência, conteúdo em Rb, banda de 90%, run length e erro de relógio tolerável, mais a contagem de 000V/B00V |

## O que cada arquivo faz

| Arquivo | Função |
| --- | --- |
| `codigos.py` | Codificadores (NRZ-L, RZ, AMI, HDB3), decodificador do HDB3, formato dos pulsos (retangular e Manchester) e registro `CODIGOS` |
| `imagem.py` | Converte uma imagem em bits (8 bits/pixel ou 1 bit/pixel); sem imagem, usa uma imagem sintética |
| `analise.py` | DEP por Welch, nível DC, conteúdo em Rb, banda de 90%, run length, erro de relógio tolerável |
| `teoria.py` | DEPs teóricas dos 5 códigos (bits independentes) e a DEP "com R_n medidos" (fórmula da aula com a estatística real dos bits) |
| `simular.py` | Programa principal: roda tudo, gera figuras e tabela |
| `demo_hdb3.py` | Mostra as substituições 000V/B00V e a alternância das violações para a sequência `BITS` |
| `testes.py` | Testes automáticos de cada código, das DEPs teóricas e das medidas |
| `PREVISAO_TEORICA.md` | Rascunho da seção de resultados previstos do relatório |

## Tarefas do enunciado → onde estão

1. **Implementar os códigos:** `codigos.py`.
2. **Bits a partir de imagem:** `imagem.py` (parâmetros `IMAGEM`, `MODO`, `TAMANHO` em `simular.py`).
3. **DEP por Welch × teórica, DC, conteúdo em Rb, banda de 90%:** `simular.py` → `dep_*.png` e `metricas.md`.
4. **Run length, relógio, regras do HDB3:** colunas "Run máx." e "Erro de relógio tolerável" em `metricas.md`; `demo_hdb3.py` → `hdb3_regras.png`; contagem de 000V/B00V e verificação da alternância no fim da tabela.
5. **Vantagens e desvantagens:** tabela final do relatório, com os números de `metricas.md`.

## Parâmetros 

Todos ficam no bloco `PARÂMETROS`, no topo de `simular.py`: basta trocar o valor e rodar de novo. No `demo_hdb3.py`, troque a sequência em `BITS`.

| Parâmetro | O que muda | Efeito esperado |
| --- | --- | --- |
| `AMPLITUDE = 2.0` | amplitude A | potência ×4 e DC ×2; banda e run length iguais |
| `RB = 2000.0` | taxa de bits | o eixo em f/Rb não muda; em Hz, a banda dobra |
| `SPS = 4` | amostras por bit | espectro "dobra" mais cedo (fs/2 = 2·Rb); a teórica amostrada continua batendo |
| `SEGMENTO = 16` ou `512` | bits por segmento do Welch | DEP mais lisa e menos detalhada / mais detalhada e mais ruidosa |
| `MODO = 'pb'` | 1 bit por pixel | run length do NRZ-L e do AMI muda bastante; o do HDB3 continua 3 |
| `FORMATO_AMI_HDB3 = 'rz'` | pulso de meio bit no AMI e no HDB3 | potência cai à metade, banda sobe (≈1,6·Rb amostrado), run length 3,5 no HDB3 |
| `SEMENTE = 7` | bits aleatórios diferentes | pequenas variações, principalmente no run length |
| `IMAGEM = 'foto.png'` | outra imagem | muda P(bit=1), DC e run length dos códigos sensíveis aos dados |
| `CODIGOS_SIM = ['NRZ-L', 'HDB3']` | quais códigos simular | roda só os escolhidos |
| `FRACAO_BANDA = 0.99` | fração da potência na banda | banda maior para todos |
| `BITS_EXEMPLO = [...]` | bits da figura `formas_de_onda.png` | mesma sequência desenhada nos 5 códigos |
