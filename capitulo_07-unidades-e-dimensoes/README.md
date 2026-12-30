[← Capítulo 6](../capitulo_06-prova-simbolica/README.md) · [Sumário](../README.md) · [Capítulo 8 →](../capitulo_08-codigo-confiavel/README.md)

# Capítulo 7. As unidades não mentem

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_07-unidades-e-dimensoes/capitulo_07.ipynb) &nbsp; [Ver o notebook](./capitulo_07.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Quanto de uma lei da física dá para descobrir sem fazer nenhum experimento, só olhando as unidades?

![À esquerda, a velocidade de queda na Terra, em Marte e na Lua forma três curvas. À direita, dividida pela raiz de g vezes h, tudo vira o mesmo número, 1,41](./imagens/aula.png)

## Uma história para começar

Uma formiga carrega várias vezes o próprio peso. Se ela tivesse o tamanho de um elefante, seria invencível? Não: ela desabaria. Ao multiplicar o tamanho por 100, a área das pernas, que sustenta, cresce $`100^2`$, e o volume, que pesa, cresce $`100^3`$. O peso ganha da resistência por um fator de 100.

Galileu já explicava isso em 1638. Ninguém precisou criar uma formiga gigante para saber. Bastou pensar em **como cada grandeza muda de escala**. Essa é a análise dimensional.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Dimensão** | A natureza da grandeza: comprimento (L), massa (M), tempo (T) |
| **Unidade** | O padrão escolhido para medi-la: metro, polegada, quilômetro |
| **Homogeneidade** | Regra de que os dois lados de uma equação, e as parcelas de uma soma, têm a mesma dimensão |
| **Número adimensional** | Combinação em que todas as unidades se cancelam |
| **Semelhança** | Situação em que modelo e original têm os mesmos números adimensionais |
| **Escala** | Razão entre um tamanho no original e no modelo |

Metro e milha são unidades diferentes de uma **mesma dimensão**. Dá para converter uma na outra. Metro e segundo têm dimensões diferentes, e nenhuma conversão os torna somáveis.

## As ideias por trás das fórmulas

### 1. Descobrir uma fórmula sem experimento

Com que velocidade uma pedra chega ao chão, depois de cair de uma altura $`h`$? Suponha que só importem $`h`$ (em m) e a gravidade $`g`$ (em m/s²). Queremos m/s. Multiplicando as duas, temos m²/s². A raiz disso é m/s. Não há outra combinação possível:

```math
v = C\,\sqrt{g\,h}
```

As unidades entregaram a forma da lei. Falta só a constante $`C`$, que um único experimento revela, $`\sqrt{2}`$ neste caso. De 5 m de altura, chega-se a 9,9 m/s, cerca de 36 km/h. E a massa? Note que não havia como encaixar quilogramas: a fórmula já avisa que o peso da pedra não importa, se desprezarmos o ar.

### 2. O teorema Pi de Buckingham, em uma frase

Se um problema tem $`n`$ grandezas e usa $`k`$ dimensões básicas, ele pode ser descrito por apenas

```math
p = n - k
```

números sem unidade. Por que isso é valioso? Testar 5 grandezas, com 10 valores cada, pede $`10^5 = 100\,000`$ ensaios. Se elas se reduzem a 2 grupos adimensionais, um deles função do outro, bastam uns **10 ensaios**. É a diferença entre um projeto inviável e uma semana de laboratório.

### 3. Os números famosos são comparações

| Número | O que compara | Pergunta que responde |
|:--|:--|:--|
| **Reynolds** | inércia ÷ viscosidade | O escoamento é calmo ou turbulento? |
| **Froude** | inércia ÷ gravidade | Como são as ondas em volta do casco? |
| **Mach** | velocidade ÷ velocidade do som | O ar vai se comprimir? |

Uma bactéria nadando e uma baleia nadando estão ambas na água, mas em mundos físicos distintos. Para a bactéria, com Reynolds minúsculo, a água se comporta como mel.

### 4. Do modelo ao real

Em um ensaio de ondas, com escala 1:16, iguala-se o número de Froude. Pela **lei de semelhança de Froude**, a velocidade diminui pela raiz da escala, e a força aumenta com o cubo:

```math
v_{\text{modelo}} = \frac{v_{\text{real}}}{\sqrt{16}}, \qquad F_{\text{real}} = 16^{3} \, F_{\text{modelo}}
```

Um navio a 8 m/s é representado por um modelo a 2 m/s, e cada newton medido no tanque vale 4 096 no mar. O cubo vem do volume: é o mesmo cubo da formiga.

## Por que isso funciona

A natureza não sabe o que é um metro, uma invenção humana. Portanto, nenhuma lei física pode depender da escolha da régua. Leis verdadeiras precisam poder ser escritas sem unidades, e toda equação que não permite isso está errada. Dessa exigência simples saem um **detector de erros** grátis e um **redutor de experimentos** poderoso.

Há uma limitação que merece honestidade: a análise só enxerga as grandezas que você listou. Se esquecer uma que importa, o resultado sai elegante e errado.

## Onde isso se usa na prática

- **Aeronáutica e automobilismo:** ensaios em túnel de vento com modelos reduzidos.
- **Obras hidráulicas:** maquetes de vertedouros e portos antes da construção.
- **Engenharia química:** passagem do reator de bancada para o de fábrica.
- **Biologia e medicina:** ajuste de dados entre animais de tamanhos diferentes.
- **Revisão de projetos:** primeira conferência de qualquer fórmula, em segundos.

## Erros comuns de quem começa

1. **Somar grandezas de dimensões diferentes.** Se aparecer, há erro anterior.
2. **Achar que unidade certa garante fórmula certa.** Ela garante que não há erro de dimensão. O fator numérico pode estar errado.
3. **Reduzir um modelo e manter a velocidade.** Quase nunca é o correto.
4. **Querer igualar todos os números ao mesmo tempo.** Raramente é possível. Escolha o fenômeno que domina e declare o que ficou de fora.

## Importância na engenharia e nas DCNs

Quase tudo que é grande foi testado pequeno. A análise dimensional é a garantia de que o teste pequeno diz algo sobre o grande.

O **art. 4º, inciso II**, inclui **conceber experimentos** que gerem resultados reais sobre fenômenos e sistemas, e o planejamento de ensaios por números adimensionais é um dos melhores exemplos disso. Física, Fenômenos de Transporte e Metodologia Científica e Tecnológica são os conteúdos básicos do **art. 9º, § 1º** diretamente ligados ao capítulo. O espírito de redução de custos atende também à viabilidade econômica citada no **inciso III**.

## Teste-se

**1.** Alguém afirma que a força do ar em um carro é $`F = \rho\,v\,A`$, com densidade em kg/m³, velocidade em m/s e área em m². Pode estar certo?

**2.** Um modelo de barco em escala 1:25 foi rebocado a 1 m/s. Que velocidade isso representa no real?

**3.** Um bolo com o dobro do tamanho em todas as direções leva quantas vezes mais massa?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Não. O produto dá kg/s, e força é kg·m/s². Falta uma velocidade: $`\rho\,v^2 A`$ tem a dimensão correta.

**2.** $`1 \times \sqrt{25} = 5`$ m/s.

**3.** $`2^3 = 8`$ vezes mais.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 7.1 | O fiscal de unidades | nada |
| 7.2 | Buckingham em uma função curta | nada |
| 7.3 | A energia escondida em fotos | nada |
| 7.4 | Do tanque de provas ao mar | nada |
| 7.5 | Quatro curvas que viram uma | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 6](../capitulo_06-prova-simbolica/README.md) · [Sumário](../README.md) · [Capítulo 8 →](../capitulo_08-codigo-confiavel/README.md)
