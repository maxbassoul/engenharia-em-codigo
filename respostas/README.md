[← Capítulo 21](../capitulo_21-gemeo-digital/README.md) · [Sumário](../README.md) · fim →

# Códigos das respostas

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/respostas/respostas.ipynb) &nbsp; [Ver o notebook](./respostas.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** O gabarito serve para conferir ou para aprender?

![À esquerda, o nível real de um tanque cai em curva e demora o dobro do que o ritmo inicial sugere. À direita, quadruplicar o fio de um pêndulo dobra o tempo de balanço](./imagens/aula.png)

## Uma história para começar

Dois alunos erram o mesmo exercício. O primeiro abre a resposta, diz "ah, claro" e segue. O segundo fecha a resposta depois de lê-la, refaz do zero e só então compara. Uma semana depois, só o segundo consegue resolver um exercício parecido.

A diferença tem nome na psicologia: a **ilusão de competência**. Reconhecer uma solução dá a mesma sensação de saber produzi-la, e são habilidades distintas. Esta pasta traz códigos de apoio às respostas do livro. O valor deles depende de como você os usa.

## Como usar esta pasta sem estragar o exercício

1. **Tente por pelo menos quinze minutos**, mesmo sem saber como terminar. O esforço prepara o cérebro para entender a explicação.
2. **Escreva o que espera encontrar:** a ordem de grandeza, a unidade, se cresce ou diminui.
3. **Abra o código e localize a primeira diferença** em relação ao seu.
4. **Feche e refaça.** Volte alguns dias depois e refaça de novo.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Função** | Trecho de código com nome, entradas e saída, reutilizável |
| **Parâmetro** | Cada dado que a função recebe |
| **Coeficiente de descarga** | Fator que desconta o estreitamento do jato ao sair pelo furo |
| **Estado** | Conjunto mínimo de grandezas que descreve o sistema agora |
| **Velocidade angular ($`\omega`$)** | Ritmo com que o ângulo muda |
| **Aproximação de ângulos pequenos** | Trocar $`\mathrm{sen}\,\theta`$ por $`\theta`$, em radianos |

## As ideias por trás das fórmulas

### 1. Por que o tanque demora o dobro

No século XVII, Evangelista Torricelli percebeu que a água sai de um furo com a velocidade que teria se tivesse **caído** da altura do nível: $`v = \sqrt{2gh}`$. Conforme o nível baixa, o jato enfraquece.

Qual é o efeito no tempo total? A velocidade do jato começa no máximo e diminui de modo uniforme até zero. A **média** é, portanto, metade da inicial, e o esvaziamento leva exatamente o **dobro** do que levaria se o ritmo do começo se mantivesse. É o que mostra a figura.

A fórmula completa destaca a razão entre os diâmetros, ao quadrado:

```math
t = \left(\frac{D}{d}\right)^{2} \frac{1}{C_d}\,\sqrt{\frac{2h}{g}}
```

Um reservatório de 1 m de diâmetro, com 1 m de água e um furo de 2 cm ($`C_d = 0{,}6`$), leva cerca de 1 880 s, ou 31 minutos. Um furo com **metade** do diâmetro multiplica o tempo por **quatro**, porque a área de passagem cai para um quarto.

### 2. Dois ritmos descrevem o pêndulo

Para prever onde um pêndulo estará daqui a um instante, a posição não basta. Uma foto não diz se ele está indo ou voltando. São necessárias **duas** grandezas, ângulo e velocidade angular, e o ritmo de cada uma:

```math
\text{ritmo do ângulo} = \omega, \qquad \text{ritmo de } \omega = -\frac{g}{\ell}\mathrm{sen}\,\theta
```

O sinal negativo conta a história toda: a gravidade puxa sempre **de volta** para o centro. É esse retorno que produz a oscilação. O truque de trocar uma equação de segunda ordem por duas de primeira vale para molas, circuitos e órbitas, e é o formato que os simuladores esperam receber.

Para balanços pequenos, o tempo de ida e volta é

```math
P = 2\pi\sqrt{\frac{\ell}{g}}
```

Com 1 m de fio, 2,0 s. Com 4 m, 4,0 s. A massa não aparece: um adulto e uma criança, em balanços de mesmo comprimento, balançam no mesmo ritmo.

## Por que escrever a resposta como função

Uma conta solta responde a uma pergunta. Uma função responde a uma **família** de perguntas. Quando o cálculo do tempo de esvaziamento recebe um nome e parâmetros, ele pode ser testado, reaproveitado e chamado milhares de vezes por outro programa. É a passagem do exercício para a ferramenta.

## Onde isso se usa na prática

- **Reservatórios e piscinas:** previsão do tempo de esvaziamento para limpeza.
- **Barragens e tanques industriais:** plano de drenagem em emergência.
- **Construção:** massas pendulares que reduzem o balanço de arranha-céus.
- **Relojoaria e geofísica:** medida do tempo e da gravidade local.

## Erros comuns

1. **Usar graus dentro de `sin`.** O Python espera radianos.
2. **Dividir o volume pela vazão inicial.** O resultado sai pela metade.
3. **Copiar a resposta e mudar os nomes.** Funciona para a nota e não para a prova.

## Importância na engenharia e nas DCNs

Conferir o próprio trabalho por um caminho independente é um hábito profissional, não uma etapa escolar.

As DCNs pedem, no **art. 4º, inciso VIII**, que o egresso saiba **aprender de forma autônoma** e adote atitude investigativa, e a autocorreção honesta é o primeiro treino para isso. O **inciso II** está presente na modelagem dos dois sistemas. O **art. 6º** incentiva metodologias de aprendizagem ativa, que é o que acontece quando o gabarito vira ponto de partida. Os conteúdos básicos são Física, Matemática, Fenômenos de Transporte e Algoritmos e Programação (**art. 9º, § 1º**).

## Teste-se

**1.** Um tanque esvazia em 40 minutos. Se o nível inicial fosse quatro vezes maior, quanto levaria?

**2.** Um pêndulo tem período de 3 s. O que acontece se o fio for encurtado para um quarto?

**3.** O mesmo pêndulo é levado à Lua, onde a gravidade é cerca de seis vezes menor. Ele fica mais rápido ou mais lento?

<details>
<summary><b>Ver respostas</b></summary>

**1.** O tempo varia com a raiz do nível: dobra, para 80 minutos.

**2.** O período cai pela metade: 1,5 s.

**3.** Mais lento, por um fator de $`\sqrt{6} \approx 2{,}4`$: cerca de 7,3 s.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| R.1 | O tempo de esvaziamento em uma função | nada |
| R.2 | Os dois ritmos de um pêndulo | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 21](../capitulo_21-gemeo-digital/README.md) · [Sumário](../README.md) · fim →
