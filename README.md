# Deslocamento e Distância Percorrida a partir da Velocidade v(t) = t² − t − 6

Trabalho de Aplicação da disciplina **Computação no Ensino e Aprendizagem de Ciência e Tecnologia (CEACT)** — Turma FI1, Licenciatura em Física, 2026/2, DQF - CCENS - UFES/Alegre.
Professor: Roberto Colistete Júnior.

🌐 **Site da aplicação:** https://tarcisio-f.github.io/Deslocamento-distancia-vt/

## Autoria
- Nathan Trolis da Silva
- Tarcisio Tomazini Filho
- Tiago Cypriano

## Descrição
Análise do movimento de um móvel em linha reta com velocidade v(t) = t² − t − 6 (m/s) no intervalo 1 s ≤ t ≤ 4 s.
Como o móvel inverte o sentido em t = 3 s, o intervalo é dividido em dois trechos ([1, 3] s com v < 0 e [3, 4] s com v > 0).
Os resultados são obtidos pelo Teorema Fundamental do Cálculo e conferidos numericamente pela Regra dos Trapézios:

| Grandeza | Valor |
|---|---|
| Área do trecho [1, 3] s | −22/3 ≈ −7,33 m |
| Área do trecho [3, 4] s | +17/6 ≈ +2,83 m |
| Deslocamento | −9/2 = −4,50 m |
| Distância total | 61/6 ≈ 10,17 m |

O gráfico (Plotly) exibe a curva de v(t) com as áreas de cada trecho preenchidas.

## Conteúdo
- `Trabalho_Aplicacao_Nathan_Trolis_da_Silva_Tarcisio_Tomazini_Filho_Tiago_Cypriano_2026-12-13.ipynb` — notebook com enunciados e código-fonte
- `index.html` — versão exportada do notebook (página do GitHub Pages)
- `deslocamento_distancia_vt.py` — código-fonte em Python
- `requirements.txt` — dependências
- `CITATION.cff` — metadados para citação
- `LICENSE` — licença MIT

## Como executar
```bash
pip install -r requirements.txt
jupyter notebook
```
Abra o arquivo `.ipynb` e execute as células em ordem.

## Como citar
SILVA, Nathan Trolis da; TOMAZINI FILHO, Tarcisio; CYPRIANO, Tiago. **Deslocamento e Distância Percorrida a partir da Velocidade v(t) = t² − t − 6**: repositório com a versão final da aplicação. Alegre: UFES, 2026. Disponível em: https://github.com/Tarcisio-F/Deslocamento-distancia-vt. Acesso em: 14 dez. 2026.

## Licença
Distribuído sob a licença MIT (ver `LICENSE`).
