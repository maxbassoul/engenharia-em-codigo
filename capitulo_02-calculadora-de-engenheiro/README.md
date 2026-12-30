[← Capítulo 1](../capitulo_01-mapa-da-mina/README.md) · [Sumário](../README.md) · [Capítulo 3 →](../capitulo_03-decidir-repetir-nomear/README.md)

# Capítulo 2. O computador como calculadora de engenheiro

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_02-calculadora-de-engenheiro/capitulo_02.ipynb) &nbsp; [Ver o notebook](./capitulo_02.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Se o computador nunca se cansa e nunca se distrai, por que ele erra contas simples?

![À esquerda, os números representáveis ficam mais espaçados à medida que crescem. À direita, a carga de flambagem cai com o quadrado do comprimento da coluna](./imagens/aula.png)

## Uma história para começar

Abra um terminal do Python e digite `0.1 + 0.2`. A resposta não é 0,3. É `0.30000000000000004`. Não há defeito na sua máquina: ela está sendo honesta sobre uma limitação que as calculadoras de bolso escondem.

A limitação é simples de explicar. Existem infinitos números entre 0 e 1, e a memória é finita. O computador escolhe, então, um conjunto limitado de números que sabe guardar e arredonda todo o resto para o vizinho mais próximo. Quase sempre isso não importa. De vez em quando, importa muito, e o engenheiro precisa reconhecer essas ocasiões.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Bit** | A menor informação possível: 0 ou 1 |
| **Inteiro (`int`)** | Número sem casas decimais, guardado de forma exata |
| **Ponto flutuante (`float`)** | Número em notação científica binária, com quantidade fixa de algarismos |
| **Texto (`str`)** | Sequência de caracteres. `"7"` é um desenho de sete, não a quantidade sete |
| **Lógico (`bool`)** | Verdadeiro ou falso |
| **Arredondamento** | Troca do número desejado pelo representável mais próximo |
| **Estouro (*overflow*)** | Tentativa de guardar um valor maior do que o espaço reservado |
| **Cancelamento** | Perda de algarismos úteis ao subtrair números quase iguais |

O **tipo** de um dado diz à máquina o que se pode fazer com ele. Somar dois números é uma coisa, juntar dois textos é outra, e o símbolo `+` serve para as duas. Boa parte dos defeitos em sistemas que recebem dados de sensores vem de tratar texto como se fosse número.

## As ideias por trás das fórmulas

### 1. Quantos números cabem em $`b`$ bits

Cada bit dobra a quantidade de combinações. Com 1 bit há 2, com 2 bits há 4 e com $`b`$ bits há

```math
\text{combinações} = 2^{b}
```

Se metade delas for usada para os negativos, arranjo chamado de **complemento de dois**, o maior inteiro com sinal é $`2^{b-1}-1`$. Com 32 bits, isso dá 2 147 483 647. Muitos sistemas antigos contam o tempo em segundos a partir de 1º de janeiro de 1970 usando exatamente esse espaço. Dividindo pelo número de segundos em um ano, chega-se a cerca de 68 anos. Por isso esses relógios param de funcionar em **janeiro de 2038**. É um problema com data marcada.

### 2. A régua que se estica

Um `float` funciona como a notação científica, com número fixo de algarismos. Na figura acima, cada traço é um número que "existe" em um computador de brinquedo. Perto do zero, os traços se apertam. Longe, espaçam-se. Em consequência, o erro **relativo** é mais ou menos constante:

```math
\frac{\lvert x_{\text{guardado}} - x \rvert}{\lvert x \rvert} \lesssim 10^{-16}
```

São uns 16 algarismos confiáveis. Parece muito, e em geral é. Mas some 1 a dez quatrilhões ($`10^{16}`$) e o resultado continua dez quatrilhões: o 1 caiu entre dois traços da régua e desapareceu.

### 3. O perigo de subtrair parecidos

Quer saber o peso do gato? Suba na balança com ele e depois sem ele. Se a balança mede até 100 g, o gato sai com erro de 100 g ou mais, o que é aceitável para um gato e inútil para um passarinho. Subtrair dois números grandes e quase iguais joga fora os algarismos bons e deixa os duvidosos. O remédio é **reescrever a fórmula** para evitar a subtração, sem mudar o que ela significa.

![Subtração de 1,234 menos 1,233, algarismo por algarismo. Os três primeiros são iguais e se apagam. Só sobra o último, que já vinha arredondado](./imagens/subtracao-perigosa.png)

No desenho, os algarismos azuis são iguais e se apagam. O laranja, que já vinha arredondado, é tudo o que sobra.

### 4. Fórmulas que ensinam proporções

Uma fórmula vale menos pelo número que devolve do que pela relação que revela. A carga que faz uma coluna **esbelta**, alta e fina, escapar para o lado é a **carga crítica de flambagem**, deduzida por Euler. Ela depende do comprimento $`H`$ assim:

```math
P_{cr} \propto \frac{1}{H^{2}}
```

Dobre a altura da coluna, e ela suporta um quarto da carga. Triplique, e suporta um nono. Por isso andaimes e torres têm travamentos no meio do caminho: eles reduzem o comprimento livre.

Do mesmo modo, a tensão perdida em um cabo cresce com o comprimento e com a corrente e diminui com a grossura. Um chuveiro que puxa 25 A, a 20 m do quadro, com fio de cobre de 4 mm², perde cerca de 4,3 V, ou 2% de 220 V.

## Por que se preocupar com isso

Três propriedades tornam esses erros traiçoeiros. São **silenciosos**, porque o programa não avisa. São **acumulativos**, pois um erro minúsculo repetido dez milhões de vezes deixa de ser minúsculo. E são **sensíveis à ordem das operações**: duas fórmulas equivalentes no papel podem ter qualidades numéricas muito diferentes. Conhecer a causa é o que permite desconfiar no momento certo.

## Onde isso se usa na prática

- **Instalações elétricas:** escolher a bitola do cabo. A norma ABNT NBR 5410 estabelece limites para a queda de tensão.
- **Sistemas embarcados:** decidir se um sensor cabe em 8, 12 ou 16 bits.
- **Finanças:** guardar valores em centavos inteiros, para que nenhum centavo suma.
- **Estruturas metálicas:** verificar se uma peça comprimida falha por esmagamento ou por flambagem.
- **Jogos e simulações longas:** evitar que a posição de um objeto distante comece a tremer.

## Erros comuns de quem começa

1. **Comparar `float` com `==`.** Pergunte se a diferença é pequena, e não se é zero.
2. **Esquecer de converter o texto que chega do sensor.** `"3" * 2` dá `"33"`.
3. **Usar casas decimais como prova de qualidade.** A máquina imprime 16 algarismos mesmo quando só 2 fazem sentido.
4. **Calcular um único modo de falha.** Em projeto, quem governa é o menor dos limites.

## Importância na engenharia e nas DCNs

O computador é o instrumento de medida do engenheiro calculista. Ninguém usa um paquímetro sem saber a sua precisão, e o mesmo cuidado vale aqui.

As DCNs pedem, no **art. 4º, inciso II**, que o egresso preveja resultados por meio de modelos computacionais e saiba validá-los. Isso inclui conhecer os limites da própria ferramenta. O **inciso III** aparece quando se determinam parâmetros construtivos, como a bitola de um cabo ou a seção de uma coluna. Os conteúdos básicos envolvidos são Algoritmos e Programação, Informática, Eletricidade e Mecânica dos Sólidos (**art. 9º, § 1º**).

## Teste-se

**1.** Quantos valores diferentes um sensor de 10 bits consegue distinguir?

**2.** Uma escora de madeira cede com 8 kN. Se você colocar um travamento exatamente no meio, que impeça o deslocamento lateral, a nova carga será aproximadamente qual?

**3.** Por que uma loja não deveria guardar preços em `float`?

<details>
<summary><b>Ver respostas</b></summary>

**1.** $`2^{10} = 1024`$ valores.

**2.** O comprimento livre cai pela metade, e a carga de flambagem quadruplica: cerca de 32 kN, desde que o material não ceda antes.

**3.** Porque valores como 0,10 não têm representação binária exata, e milhões de somas acumulam centavos errados. Usam-se inteiros, em centavos, ou um tipo decimal.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 2.1 | Queda de tensão em um cabo | nada |
| 2.2 | Da mensagem do sensor ao número | nada |
| 2.3 | Cem horas de um erro minúsculo | nada |
| 2.4 | O que cabe em 16 bits | nada |
| 2.5 | Duas fórmulas iguais, dois resultados | nada |
| 2.6 | Flambagem ou escoamento, o que vem antes | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 1](../capitulo_01-mapa-da-mina/README.md) · [Sumário](../README.md) · [Capítulo 3 →](../capitulo_03-decidir-repetir-nomear/README.md)
