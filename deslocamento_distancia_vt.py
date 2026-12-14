#!/usr/bin/env python
# coding: utf-8

# # <div style="text-align:center; color:blue">Deslocamento e Distância Percorrida a partir da Velocidade v(t) = t² − t − 6</div>
# ## <div style="text-align:center">Disciplina ["Computação no Ensino e Aprendizagem de Ciência e Tecnologia" (CEACT)](https://github.com/rcolistete/CEACT_UFES_Alegre) - Turma FI1</div>
# ## <div style="text-align:center; color:red">Curso de Licenciatura em Física - 2026/2</div>
# ### <center>[DQF - CCENS](http://alegre.ufes.br/ccens/departamento-de-quimica-e-fisica) - [UFES/Alegre](http://alegre.ufes.br/)</center>
# ### <div style="text-align:center; color:green">Alunos: Nathan Trolis da Silva, Tarcisio Tomazini Filho e Tiago Cypriano</div>
# ### <div style="text-align:center">Professor: Roberto Colistete Júnior</div>
# ### <div style="text-align:center">Data de entrega: 13/12/2026</div>

# ### Enunciado
# 
# Um móvel se desloca em linha reta com velocidade dada por **v(t) = t² − t − 6** (em m/s). Analise o movimento no intervalo **1 s ≤ t ≤ 4 s**, determinando o **deslocamento** e a **distância total percorrida**, e represente graficamente as áreas associadas à integral da velocidade.

# ### 1. Instalação das bibliotecas
# 
# Instalação do **NumPy** (cálculo numérico) e do **Plotly** (gráficos interativos), bibliotecas utilizadas na resolução.

# In[2]:


pip install numpy plotly

# ### 2. Importação das bibliotecas
# 
# O NumPy é importado como `np` e o módulo `plotly.graph_objects` como `go`.

# In[ ]:


import numpy as np
import plotly.graph_objects as go

# ### 3. Função velocidade
# 
# A função `velocidade(t)` retorna a velocidade do móvel, v(t) = t² − t − 6, em m/s.

# In[ ]:


def velocidade(t):
    """Função velocidade v(t) = t² - t - 6 (em m/s)."""
    return t**2 - t - 6

# ### 4. Função primitiva
# 
# A função `primitiva(t)` retorna a antiderivada de v(t), F(t) = t³/3 − t²/2 − 6t, usada na aplicação do Teorema Fundamental do Cálculo.

# In[ ]:


def primitiva(t):
    """Antiderivada de v(t): F(t) = t³/3 - t²/2 - 6t."""
    return (t**3) / 3 - (t**2) / 2 - 6 * t

# ### 5. Integral numérica
# 
# A função `integral_numerica(y, t)` aproxima a integral definida pela **Regra dos Trapézios**, servindo para conferir os resultados exatos.

# In[ ]:


def integral_numerica(y, t):
    """Calcula a integral definida aproximada pela Regra dos Trapézios."""
    return np.sum((y[:-1] + y[1:]) / 2 * np.diff(t))

# ### 6. Intervalos de tempo e valores da velocidade
# 
# Como o móvel muda de sentido em **t = 3 s** (onde v = 0), o intervalo de análise é dividido em dois trechos: [1, 3] s, com v < 0, e [3, 4] s, com v > 0. Também é criado o intervalo total [1, 4] s, e a velocidade é calculada em cada um deles.

# In[ ]:


# Intervalos separados no ponto de mudança de sentido (t = 3 s)
t_neg = np.linspace(1.0, 3.0, 200)
t_pos = np.linspace(3.0, 4.0, 100)
t_total = np.linspace(1.0, 4.0, 300)

v_neg = velocidade(t_neg)
v_pos = velocidade(t_pos)
v_total = velocidade(t_total)

# ### 7. Resultados exatos
# 
# Pelo Teorema Fundamental do Cálculo, obtêm-se as áreas sob a curva em cada trecho, o **deslocamento** (soma das áreas com sinal) e a **distância total** (soma dos módulos das áreas).

# In[ ]:


# Resultados exatos (Teorema Fundamental do Cálculo)
area_neg = primitiva(3.0) - primitiva(1.0)        # -22/3 ≈ -7,33 m
area_pos = primitiva(4.0) - primitiva(3.0)        # +17/6 ≈ +2,83 m
deslocamento = area_neg + area_pos                # -9/2  = -4,50 m
distancia_total = abs(area_neg) + abs(area_pos)   #  61/6 ≈ 10,17 m

# ### 8. Conferência numérica
# 
# O deslocamento e a distância total são calculados também pela Regra dos Trapézios, integrando v(t) e |v(t)|, respectivamente, para comparação com os valores exatos.

# In[ ]:


# Conferência numérica
deslocamento_num = integral_numerica(v_total, t_total)
distancia_num = integral_numerica(np.abs(v_total), t_total)

# ### 9. Apresentação dos resultados
# 
# São impressas as áreas de cada trecho, o deslocamento e a distância total, com os valores exatos ao lado dos valores numéricos.

# In[10]:


print(f"Área negativa [1, 3]:       {area_neg:+.2f} m  (-22/3 m)")
print(f"Área positiva [3, 4]:       {area_pos:+.2f} m  (+17/6 m)")
print("-" * 46)
print(f"Deslocamento (exato):       {deslocamento:+.2f} m  (numérico: {deslocamento_num:+.2f} m)")
print(f"Distância total (exata):    {distancia_total:+.2f} m  (numérico: {distancia_num:+.2f} m)")

# ### 10. Construção do gráfico: trecho negativo
# 
# A figura é criada com a curva de v(t) no intervalo [1, 3] s e a área sob ela preenchida, representando o movimento para a esquerda (v < 0).

# In[ ]:


fig = go.Figure()

# 1. Área negativa: movimento para a esquerda em [1, 3]
fig.add_trace(go.Scatter(
    x=t_neg,
    y=v_neg,
    mode="lines",
    fill="tozeroy",
    fillcolor="rgba(231, 111, 81, 0.30)",
    line=dict(color="#d64527", width=3.5),
    name="Movimento para a esquerda (v < 0)",
    hovertemplate="t = %{x:.2f} s<br>v(t) = %{y:.2f} m/s<extra>Trecho negativo</extra>"
))

# ### 11. Gráfico: trecho positivo
# 
# A curva de v(t) no intervalo [3, 4] s é adicionada com a área preenchida, representando o movimento para a direita (v > 0).

# In[ ]:


# 2. Área positiva: movimento para a direita em [3, 4]
fig.add_trace(go.Scatter(
    x=t_pos,
    y=v_pos,
    mode="lines",
    fill="tozeroy",
    fillcolor="rgba(31, 119, 180, 0.30)",
    line=dict(color="#1f77b4", width=3.5),
    name="Movimento para a direita (v > 0)",
    hovertemplate="t = %{x:.2f} s<br>v(t) = %{y:.2f} m/s<extra>Trecho positivo</extra>"
))

# ### 12. Gráfico: pontos-chave
# 
# São marcados no gráfico os pontos de início (t = 1 s), de reversão do movimento (t = 3 s) e de fim (t = 4 s), com seus respectivos rótulos.

# In[ ]:


# 3. Pontos-chave (início, reversão e fim)
fig.add_trace(go.Scatter(
    x=[1.0, 3.0, 4.0],
    y=[-6.0, 0.0, 6.0],
    mode="markers+text",
    text=["Início (1 s; −6 m/s)", "Reversão (3 s; 0 m/s)", "Fim (4 s; +6 m/s)"],
    textposition=["bottom right", "top left", "top left"],
    textfont=dict(size=12, color="#222222"),
    marker=dict(
        size=[10, 13, 10],
        symbol=["circle", "diamond", "circle"],
        color=["#d64527", "#111111", "#1f77b4"],
        line=dict(color="white", width=1.5)
    ),
    showlegend=False,
    hovertemplate="t = %{x:.1f} s<br>v = %{y:+.1f} m/s<extra>Ponto-chave</extra>"
))

# ### 13. Gráfico: linhas de referência
# 
# O eixo v = 0 é destacado e uma linha vertical tracejada marca t = 3 s, instante da mudança de sentido.

# In[ ]:


# Linhas de referência: eixo v = 0 em destaque e linha tracejada em t = 3 s
fig.add_hline(y=0, line_color="#222222", line_width=1.8)
fig.add_vline(x=3.0, line_dash="dot", line_color="#666666", line_width=1.5)

# ### 14. Gráfico: rótulos e quadro de resultados
# 
# São inseridos os rótulos com o valor de cada área (Área 1 e Área 2) e um quadro-resumo com o deslocamento e a distância total.

# In[ ]:


# Rótulo direto dentro da área negativa
fig.add_annotation(
    x=1.75, y=-2.1,
    text=f"<b>Área 1 = {area_neg:.2f} m</b><br>Deslocamento negativo",
    showarrow=False,
    font=dict(size=13, color="#9e2a12"),
    bgcolor="rgba(255, 255, 255, 0.78)",
    bordercolor="#d64527",
    borderwidth=1,
    borderpad=5
)

# Rótulo com seta apontando para a área positiva (evita apertar o texto na ponta)
fig.add_annotation(
    x=3.68, y=1.5,
    ax=3.18, ay=4.1,
    axref="x", ayref="y",
    text=f"<b>Área 2 = +{area_pos:.2f} m</b><br>Deslocamento positivo",
    showarrow=True,
    arrowhead=2,
    arrowcolor="#1f77b4",
    arrowwidth=1.8,
    font=dict(size=13, color="#124e78"),
    bgcolor="rgba(255, 255, 255, 0.88)",
    bordercolor="#1f77b4",
    borderwidth=1,
    borderpad=5
)

# Quadro de resumo das integrais no canto superior esquerdo (área livre)
fig.add_annotation(
    xref="paper", yref="paper",
    x=0.02, y=0.96,
    xanchor="left", yanchor="top",
    align="left",
    showarrow=False,
    text=(
        "<b>Resultados das Integrais (1 ≤ t ≤ 4 s)</b><br>"
        f"• Deslocamento (∫ v dt): <b>{deslocamento:.2f} m</b><br>"
        f"• Distância total (∫ |v| dt): <b>{distancia_total:.2f} m</b>"
    ),
    font=dict(size=13, color="#222222"),
    bgcolor="rgba(248, 249, 250, 0.95)",
    bordercolor="#adb5bd",
    borderwidth=1.2,
    borderpad=8
)

# ### 15. Gráfico: formatação
# 
# Título, eixos, tema, altura, legenda e margens da figura são configurados.

# In[ ]:


fig.update_layout(
    title=dict(
        text="<b>Velocidade v(t) = t² − t − 6: Deslocamento vs. Distância Percorrida</b>",
        x=0.5,
        font=dict(size=17)
    ),
    xaxis=dict(
        title="Tempo t (s)",
        range=[0.85, 4.2],
        dtick=0.5,
        showgrid=True,
        gridcolor="rgba(0, 0, 0, 0.08)"
    ),
    yaxis=dict(
        title="Velocidade v (m/s)",
        range=[-7.5, 7.5],
        dtick=2,
        showgrid=True,
        gridcolor="rgba(0, 0, 0, 0.08)"
    ),
    template="plotly_white",
    height=560,
    font=dict(size=13),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="center",
        x=0.5
    ),
    margin=dict(t=95, b=55, l=65, r=30)
)

# ### 16. Exibição do gráfico
# 
# A figura final é exibida.

# In[11]:


fig.show()

# ---
# ### Referências
# 
# SILVA, Nathan Trolis da; TOMAZINI FILHO, Tarcisio; CYPRIANO, Tiago. **Deslocamento e Distância Percorrida a partir da Velocidade v(t) = t² − t − 6**: site da aplicação. Alegre: UFES, 2026. Disponível em: https://tarcisio-f.github.io/Deslocamento-distancia-vt/. Acesso em: 14 dez. 2026.
# 
# SILVA, Nathan Trolis da; TOMAZINI FILHO, Tarcisio; CYPRIANO, Tiago. **Deslocamento e Distância Percorrida a partir da Velocidade v(t) = t² − t − 6**: repositório com a versão final da aplicação (código-fonte, notebook e descrição). Alegre: UFES, 2026. Disponível em: https://github.com/Tarcisio-F/Deslocamento-distancia-vt. Acesso em: 14 dez. 2026.
