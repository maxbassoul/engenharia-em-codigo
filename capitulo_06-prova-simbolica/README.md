[← Capítulo 5](../capitulo_05-vetores-e-graficos/README.md) · [Sumário](../README.md) · [Capítulo 7 →](../capitulo_07-unidades-e-dimensoes/README.md)

# Capítulo 6. A prova simbólica

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_06-prova-simbolica/capitulo_06.ipynb) &nbsp; [Ver o notebook](./capitulo_06.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como ter certeza de que uma fórmula está certa antes de colocar nela o primeiro número?

![À esquerda, a área de um cercado atinge o máximo onde a inclinação da curva é zero. À direita, o erro de trocar seno de x por x cresce com o ângulo](./imagens/aula.png)

## Uma história para começar

Você tem 40 metros de tela e quer cercar a maior horta retangular possível. Pode testar: 5 por 15 dá 75 m², 8 por 12 dá 96 m², 10 por 10 dá 100 m². Parece que o quadrado ganha. Mas e 9,7 por 10,3? E 9,99 por 10,01? Testar números nunca acaba.

Agora troque os números por letras. Se um lado mede $`x`$, o outro mede $`20 - x`$, e a área é $`x(20-x)`$. Uma única conta com letras responde a **todos os casos de uma vez**. Essa é a força da matemática simbólica, e o computador aprendeu a praticá-la.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Cálculo numérico** | Trabalha com valores e devolve um valor, quase sempre arredondado |
| **Cálculo simbólico** | Trabalha com letras e devolve uma expressão exata |
| **Derivada** | Inclinação: quanto uma grandeza muda quando outra muda um pouquinho |
| **Integral** | Acúmulo: a soma de infinitas fatias |
| **Condição de contorno** | O que se sabe de antemão nas pontas, como "aqui a viga não desce" |
| **Resíduo** | O que sobra ao pôr a solução de volta na equação. O certo é sobrar zero |
| **Aproximação** | Expressão mais simples que serve dentro de certos limites |

Um programa simbólico guarda $`1/3`$ como "um terço", e não como 0,3333. Guarda a raiz de 2 como raiz de 2. O arredondamento só acontece no fim, se você pedir.

## As ideias por trás das fórmulas

### 1. O topo da montanha é plano

Volte à horta. A área cresce, chega ao máximo e diminui. No ponto mais alto, a inclinação é **zero**. Basta então derivar e igualar a zero:

```math
A(x) = 20x - x^{2}, \qquad \frac{dA}{dx} = 20 - 2x = 0 \;\Rightarrow\; x = 10
```

Dez por dez, provado para qualquer caso, sem testar nenhum. O mesmo raciocínio acha a carga elétrica que recebe mais potência (o **teorema da máxima transferência de potência**), o ângulo do maior alcance e o lote de compra mais barato.

### 2. A cadeia da viga

Uma viga carregada responde em uma sequência em que cada elo é a soma acumulada (integral) do anterior. É a teoria de vigas de **Euler e Bernoulli**:

```math
\text{carga} \to \text{força cortante} \to \text{momento fletor} \to \text{inclinação} \to \text{deslocamento}
```

São quatro integrações entre a carga e a flecha, que é o quanto a viga desce. Por isso o comprimento aparece elevado à quarta potência:

```math
\text{flecha} \propto \frac{(\text{carga por metro}) \times L^{4}}{E\,I}
```

Dobre o vão e a flecha fica $`2^4 = 16`$ vezes maior. Embaixo estão os dois modos de lutar contra isso: $`E`$, a rigidez do **material**, e $`I`$, a eficiência da **forma**. Uma régua deitada dobra facilmente e, em pé, quase não dobra. O material é o mesmo e só mudou $`I`$.

### 3. O equilíbrio como instrumento de medida

Uma balança de pratos não precisa ser graduada: basta que fique nivelada. A ponte de Wheatstone faz isso com resistores. Quando os dois lados se equilibram, a razão entre as resistências é igual nos dois. É a **condição de equilíbrio da ponte de Wheatstone**:

```math
\frac{R_1}{R_2} = \frac{R_3}{R_4}
```

Com $`R_1 = 100`$, $`R_2 = 200`$ e $`R_3 = 330`$ ohms, o resistor desconhecido vale $`200 \times 330 / 100 = 660`$ ohms. A tensão da bateria nem entra na conta, e por isso uma bateria fraca não estraga a medida.

### 4. Aproximar sabendo o erro

Para ângulos pequenos, em radianos, vale $`\mathrm{sen}\, x \approx x`$. Quão pequenos? A **série de Taylor** escreve a função como uma soma de termos cada vez menores, e o primeiro termo desprezado indica o tamanho do erro:

```math
\mathrm{sen}\, x = x - \frac{x^{3}}{6} + \dots
```

Em 10°, o erro é de 0,5%. Em 30°, já é de 4,7%. Uma aproximação boa é a que vem com a sua **validade**, como um remédio.

## Por que a volta é tão importante quanto a ida

Achar a solução de uma equação pode ser difícil. **Conferir** é fácil: coloque a resposta na equação original e veja se sobra zero. É a prova real da divisão, que você fez na escola, aplicada a problemas de engenharia. O resíduo é barato de calcular e não depende do caminho que levou à solução, portanto apanha erros que uma releitura não apanharia.

## Onde isso se usa na prática

- **Estruturas:** dedução de fórmulas para vigas, lajes e pisos de forma não convencional.
- **Instrumentação:** projeto de balanças e células de carga, que usam pontes de resistores.
- **Eletrônica de potência e áudio:** casamento entre fonte e carga.
- **Robótica:** geração automática das equações de movimento de um braço.
- **Ensino:** conferência de listas de exercícios sem depender do gabarito.

## Erros comuns de quem começa

1. **Substituir números cedo demais.** Perde-se a visão de como a resposta depende de cada variável.
2. **Esquecer as hipóteses.** Raiz de $`x^2`$ só é $`x`$ se $`x`$ for positivo. O programa precisa ser avisado.
3. **Aceitar toda solução algébrica.** A equação pode devolver um comprimento negativo, e cabe a você descartá-lo.
4. **Achar que derivada zero é sempre máximo.** Pode ser mínimo. A segunda derivada desempata.

## Importância na engenharia e nas DCNs

Uma fórmula com letras é um projeto que serve para mil obras. Ela mostra quais alavancas existem e qual pesa mais.

O **art. 4º, inciso II**, pede que o egresso modele fenômenos com ferramentas **matemáticas** e verifique os modelos, exatamente o que faz o cálculo do resíduo. O **inciso III** aparece quando a fórmula é invertida para determinar o perfil mínimo de uma viga. Matemática, Mecânica dos Sólidos e Eletricidade são os conteúdos básicos em jogo (**art. 9º, § 1º**).

## Teste-se

**1.** Uma prateleira de 80 cm desce 2 mm. Com a mesma carga por metro e a mesma tábua, quanto desce uma de 160 cm?

**2.** Você tem uma solução complicada para uma equação diferencial, tirada da internet. Como saber se está certa sem refazê-la?

**3.** Por que uma viga em "I" concentra material longe do centro?

<details>
<summary><b>Ver respostas</b></summary>

**1.** O comprimento dobrou, então a flecha é $`2^4 = 16`$ vezes maior: 32 mm.

**2.** Derive a solução, substitua na equação e verifique se o resíduo é zero. Confira também se ela respeita os valores conhecidos nas pontas.

**3.** Porque o material afastado do centro contribui muito mais para $`I`$. Com a mesma quantidade de aço, a viga fica bem mais rígida.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 6.1 | Letras que o computador entende | nada |
| 6.2 | A flecha da viga, letra por letra | nada |
| 6.3 | Da fórmula ao desenho | Código 6.2 |
| 6.4 | A carga que recebe mais potência | nada |
| 6.5 | A ponte de Wheatstone resolvida por letras | nada |
| 6.6 | Uma fórmula curta e o seu erro | Código 6.5 |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 5](../capitulo_05-vetores-e-graficos/README.md) · [Sumário](../README.md) · [Capítulo 7 →](../capitulo_07-unidades-e-dimensoes/README.md)
