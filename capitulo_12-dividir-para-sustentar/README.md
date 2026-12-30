[← Capítulo 11](../capitulo_11-quanto-eu-nao-sei/README.md) · [Sumário](../README.md) · [Capítulo 13 →](../capitulo_13-calor-e-agua/README.md)

# Capítulo 12. Dividir para sustentar

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_12-dividir-para-sustentar/capitulo_12.ipynb) &nbsp; [Ver o notebook](./capitulo_12.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como prever o comportamento de uma ponte inteira conhecendo apenas o comportamento de um pedacinho dela?

![À esquerda, a ressonância: com pouco amortecimento, o balanço aumenta dez vezes quando o ritmo do empurrão coincide com o natural. À direita, a tensão na borda de um furo é três vezes a tensão distante](./imagens/aula.png)

## Uma história para começar

Em novembro de 1940, a ponte de Tacoma Narrows, nos Estados Unidos, começou a torcer sob um vento de uns 64 km/h, que não tinha nada de extraordinário. Ela resistia bem ao peso e ao empurrão do vento parado. O que ninguém havia considerado direito foi a **conversa** entre o vento e o movimento da própria ponte: cada torção alterava o fluxo do ar, que alimentava a torção seguinte. Em poucas horas, o vão central caiu.

Estruturas não são objetos inertes. São molas enormes, que se deformam, vibram e concentram esforços em lugares inesperados. A estratégia para entendê-las é antiga: dividir em partes simples e depois juntá-las.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Força** | Empurrão ou puxão, em newtons (N) |
| **Tensão ($`\sigma`$)** | Força distribuída pela área, em pascals (Pa) |
| **Deformação ($`\varepsilon`$)** | Quanto o material esticou em relação ao tamanho original |
| **Rigidez ($`k`$)** | Força necessária para deslocar uma unidade |
| **Módulo de elasticidade ($`E`$)** | Rigidez própria do material |
| **Tração e compressão** | Esticar e apertar |
| **Nó e elemento** | Pontos de encontro e pedaços que os ligam |
| **Frequência natural** | Ritmo em que a estrutura balança sozinha |
| **Elementos finitos** | Método que divide um corpo em pedaços simples e soma os seus efeitos |

Força e tensão são confundidas o tempo todo. Uma pessoa de salto fino marca o piso de madeira, e a mesma pessoa de tênis não marca. A força é igual. A área mudou e, com ela, a tensão.

## As ideias por trás das fórmulas

### 1. Tudo é mola

Robert Hooke resumiu em 1678: a deformação é proporcional à força. Para uma mola, $`F = k\,u`$. É a **lei de Hooke**. Uma barra de aço também é uma mola, muito dura, com esta **rigidez axial**, isto é, no sentido do comprimento:

```math
k = \frac{E\,A}{L}
```

Leia como uma receita: mais material ($`A`$) endurece, mais comprimento ($`L`$) amolece. Uma barra de aço de 2 m e 100 mm², puxada com 10 kN (o peso de cerca de uma tonelada), estica **1 mm**. Pouco, mas não zero.

### 2. Juntar molas

Em **paralelo**, elas dividem a carga e as rigidezes se somam: 200 e 300 N/m viram 500. Em **série**, cada uma sente a força toda, e o conjunto fica mais mole que a mais mole delas:

```math
\frac{1}{k_{\text{total}}} = \frac{1}{200} + \frac{1}{300} \;\Rightarrow\; k_{\text{total}} = 120\ \text{N/m}
```

Com 60 N, o par em série cede 50 cm, e o par em paralelo, 12 cm.

### 3. A tabela que organiza a estrutura

Com duas molas, a conta cabe no papel. Com vinte mil, é preciso organização. Para cada pedaço escreve-se uma pequena tabela que diz como a força em cada ponta depende do deslocamento das duas pontas. Cada tabela é uma **matriz de rigidez**, e cada deslocamento possível de um ponto é um **grau de liberdade**. Depois, somam-se as tabelas nos lugares certos, e surge a **equação de equilíbrio**:

```math
\mathbf{K}\,\mathbf{u} = \mathbf{F}
```

É a lei de Hooke outra vez, agora com letras em negrito que representam listas e tabelas: rigidez da estrutura, vezes deslocamentos, igual a forças. Este é o **método dos elementos finitos**. O computador resolve o sistema, e a inteligência está em escolher bem os pedaços, os apoios e as cargas.

### 4. O ritmo próprio

Empurrar uma criança no balanço exige pouca força, desde que no momento certo. Toda estrutura tem um ritmo natural, a **frequência natural**, determinada por rigidez e massa:

```math
f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}
```

Mais rígida, mais rápida. Mais pesada, mais lenta. Com $`k = 800`$ N/m e $`m = 2`$ kg, o ritmo é de 3,2 oscilações por segundo. Se o empurrão vier a 90% desse ritmo, sem amortecimento, o balanço cresce mais de 5 vezes. Em 100%, o único limite é o amortecimento. Quem balança de vários modos tem vários ritmos, e eles saem de uma conta que a matemática chama de problema de **autovalores**. Projetar é manter os dois ritmos afastados ou aumentar a capacidade de dissipar energia.

### 5. Por que o papel rasga no picote

Imagine as linhas de força como faixas de trânsito em uma avenida. Um furo é uma obra no meio da pista: os carros se apertam ao lado dela. Em uma chapa larga, com um pequeno furo redondo, a tensão na borda chega a **3 vezes** a tensão distante, resultado conhecido como **solução de Kirsch**, seja qual for o tamanho do furo, desde que pequeno em relação à chapa. Cantos vivos são ainda piores. Nos anos 1950, os jatos Comet se romperam por fadiga iniciada em aberturas da fuselagem, e o projeto de aviões mudou.

## Por que dividir funciona

Uma curva complicada, vista bem de perto, parece reta. O deslocamento dentro de um pedaço pequeno pode ser descrito por uma função muito simples, e o erro diminui conforme os pedaços encolhem. Daí a regra de ouro: **refine a malha até o resultado parar de mudar**. E coloque mais pedaços onde a tensão varia depressa, como ao redor dos furos.

## Onde isso se usa na prática

- **Construção civil:** edifícios, pontes, coberturas e torres eólicas.
- **Indústria automotiva:** simulação de colisões antes do primeiro protótipo.
- **Aeronáutica:** asas, fuselagens e análise de vibração.
- **Medicina:** próteses de quadril e implantes dentários.
- **Conforto:** pisos de academias e passarelas que não balançam com os passos.

## Erros comuns de quem começa

1. **Errar os apoios.** Uma ponta presa demais ou de menos muda tudo, e o programa não avisa.
2. **Confiar no colorido.** Confira se a soma das reações é igual à soma das cargas.
3. **Usar uma malha só.** Sem comparação, não se sabe se convergiu.
4. **Esquecer o movimento.** Resistir ao peso não garante resistir à vibração.

## Importância na engenharia e nas DCNs

A segurança de pessoas depende de prever, antes de construir, como a estrutura vai se comportar. A simulação permite falhar no computador, onde ninguém se machuca.

**Mecânica dos Sólidos**, **Ciência dos Materiais**, Física e Matemática são conteúdos básicos (**art. 9º, § 1º**). O **art. 4º** aparece no **inciso II**, prever resultados com modelos e validá-los, e no **inciso III**, determinar parâmetros construtivos. A responsabilidade técnica por uma estrutura, formalizada no Brasil pela ART registrada no Crea, dá sentido concreto ao **inciso VII**. Normas como a NBR 6118 (concreto), a NBR 8800 (aço) e a NBR 6123 (vento) traduzem esses conceitos em exigências.

## Teste-se

**1.** Uma barra é trocada por outra do mesmo material, com o dobro do comprimento e o dobro da área. A rigidez muda?

**2.** Para afastar um piso da ressonância, o projetista quer dobrar a frequência natural sem mexer na massa. Quanto precisa aumentar a rigidez?

**3.** Um simulador deu tensão máxima de 80, 95 e 97 MPa com malhas cada vez mais finas. Já dá para confiar?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Não. Em $`EA/L`$, os dois fatores 2 se cancelam.

**2.** A frequência varia com a raiz de $`k`$. Para dobrá-la, a rigidez precisa ser 4 vezes maior.

**3.** O resultado está estabilizando: a última mudança foi de cerca de 2%. Falta conferir apoios, cargas e a hipótese do material.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 12.1 | Duas molas e uma matriz | nada |
| 12.2 | Uma ponte de treliça | nada |
| 12.3 | Uma prateleira em pedaços | nada |
| 12.4 | Como um prédio dança | nada |
| 12.5 | Por que o rasgo começa no furo | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 11](../capitulo_11-quanto-eu-nao-sei/README.md) · [Sumário](../README.md) · [Capítulo 13 →](../capitulo_13-calor-e-agua/README.md)
