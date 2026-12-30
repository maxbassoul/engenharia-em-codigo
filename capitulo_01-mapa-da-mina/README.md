← início · [Sumário](../README.md) · [Capítulo 2 →](../capitulo_02-calculadora-de-engenheiro/README.md)

# Capítulo 1. O mapa da mina

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_01-mapa-da-mina/capitulo_01.ipynb) &nbsp; [Ver o notebook](./capitulo_01.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como transformar uma situação do mundo real em algo que um computador consegue calcular, sem perder a confiança no resultado?

![Cinco etapas em sequência: situação real, modelo, matemática, código e verificação, com uma seta que volta ao começo](./imagens/aula.png)

## Uma história para começar

Em julho de 1983, um Boeing 767 da Air Canada ficou sem combustível em pleno voo, sobre o interior do Canadá. O avião planou até uma antiga base aérea em Gimli, e ninguém morreu. A causa não foi um motor defeituoso. Foi uma conta. A empresa estava migrando para o sistema métrico, o voo precisava de 22 300 **quilogramas** de combustível, e a equipe usou no cálculo um fator de conversão em **libras** por litro.

Repare no que não falhou: ninguém errou a multiplicação. O número saiu certo, só que respondia a outra pergunta. Boa parte dos desastres de cálculo na engenharia tem essa cara. Por isso, antes de aprender a programar, vale aprender o caminho que leva um problema até o programa.

## Conceitos e definições

| Termo | O que quer dizer | Uma comparação |
|:--|:--|:--|
| **Modelo** | Versão simplificada da realidade, feita para responder a uma pergunta | Um mapa do metrô: errado nas distâncias, perfeito para trocar de linha |
| **Hipótese** | Aquilo que você decide ignorar, ou supor, ao montar o modelo | "Vou desprezar o vento" |
| **Grandeza** | Algo que se mede: comprimento, tempo, massa, força | O que está escrito na régua, com a unidade junto |
| **Algoritmo** | Sequência finita de passos sem ambiguidade | Uma receita que até um robô conseguiria seguir |
| **Simulação** | Imitação do comportamento de um sistema, passo a passo | Avançar um filme quadro a quadro |
| **Verificação** | Conferir se a conta foi feita corretamente | "Resolvi certo a equação?" |
| **Validação** | Conferir, contra o mundo real, se aquela era a conta adequada | "Resolvi a equação certa?" |

As duas últimas são as mais confundidas. Um programa pode estar verificado, sem nenhum erro de cálculo, e ser inválido porque descreve um tanque retangular quando o seu é cilíndrico.

## As ideias por trás das fórmulas

### 1. O balanço, mãe de quase todas as equações

Pense na sua conta bancária: o saldo muda conforme o que entra menos o que sai. Com água, calor, carga elétrica ou pessoas em uma fila, a frase é a mesma:

```math
\text{ritmo de mudança} = \text{entra} - \text{sai}
```

Em linguagem matemática, "ritmo de mudança" é uma **derivada**. Se $`x`$ é a quantidade guardada e $`t`$ é o tempo, escrevemos

```math
\frac{dx}{dt} = \text{entra} - \text{sai}
```

Leia $`dx/dt`$ como "quanto $`x`$ muda por unidade de tempo". É a mesma ideia do velocímetro: quilômetros por hora é o ritmo em que a posição muda. Uma equação que contém esse ritmo chama-se **equação diferencial**.

### 2. Andar no tempo com passos curtos

Imagine um remédio que o corpo elimina à razão de 20% por hora. Quanto resta depois de três horas, começando com 100 mg? O jeito mais direto é o **método de Euler explícito**: olhe o ritmo agora, suponha que ele valha durante um pequeno passo $`\Delta t`$ e avance.

```math
x_{\text{depois}} = x_{\text{agora}} + \Delta t \times (\text{ritmo agora})
```

| Hora | Euler, passo de 1 h | Valor exato |
|:-:|:-:|:-:|
| 0 | 100,0 mg | 100,0 mg |
| 1 | 80,0 mg | 81,9 mg |
| 2 | 64,0 mg | 67,0 mg |
| 3 | 51,2 mg | 54,9 mg |

O método erra para baixo porque, dentro de cada hora, a eliminação vai ficando mais lenta e ele não percebe. Passos menores percebem mais cedo. O preço é fazer mais contas.

### 3. O custo de crescer

Quantas contas o computador faz quando o problema dobra de tamanho? É o caso da **eliminação de Gauss**, o método clássico para resolver um **sistema de equações lineares**: várias equações com várias incógnitas, todas ligadas entre si. Nela, o custo cresce com o **cubo** do tamanho $`n`$, e

```math
\frac{\text{custo de } 2n}{\text{custo de } n} = \frac{(2n)^3}{n^3} = 8
```

Dobrar o problema custa 8 vezes mais. Se cada incógnita só se liga às vizinhas, como em uma viga dividida em trechos em fila, um método que aproveita isso (o **algoritmo de Thomas**) tem custo em linha reta, e dobrar o problema só dobra a espera. Essa diferença decide se a resposta sai hoje ou no mês que vem, e nenhum computador novo compensa um método ruim por muito tempo.

## Por que trabalhar assim

Existe uma razão para usar três caminhos (dedução no papel, conta com unidades e simulação) para o mesmo problema: **erros de naturezas diferentes raramente coincidem**. Um sinal trocado na dedução não aparece na simulação. Uma unidade confundida não sobrevive a uma ferramenta que confere dimensões. Quando três caminhos independentes chegam ao mesmo número, a chance de os três estarem errados do mesmo modo é pequena.

Há também uma razão econômica. Descobrir um erro no papel custa uma borracha. Descobrir na obra custa a obra.

## Onde isso se usa na prática

- **Saneamento:** prever em quanto tempo um reservatório esvazia durante uma manutenção.
- **Farmácia e biomedicina:** definir o intervalo entre doses.
- **Logística:** estimar o tamanho de uma fila em função de chegadas e atendimentos.
- **Energia:** acompanhar a carga de uma bateria, que também é um balanço de entra e sai.
- **Epidemiologia:** projetar o número de infectados dia a dia.

## Erros comuns de quem começa

1. **Tratar o modelo como se fosse a realidade.** Todo modelo tem um prazo de validade. Anote as hipóteses ao lado do resultado.
2. **Escrever números sem unidade.** "A pressão é 5" não informa nada.
3. **Confiar em casas decimais.** Um resultado com dez algarismos pode estar errado já no primeiro.
4. **Comprar velocidade antes de pensar no método.** Primeiro o algoritmo, depois a máquina.

## Importância na engenharia e nas DCNs

Toda decisão de engenharia passa por um modelo, mesmo quando ele está só na cabeça de quem decide. Escrevê-lo em código obriga a declarar as hipóteses e permite que outra pessoa confira o raciocínio.

Nas Diretrizes Curriculares Nacionais, este capítulo conversa sobretudo com o **art. 4º, inciso II**: analisar e compreender fenômenos por meio de modelos, usar ferramentas matemáticas e computacionais para prever resultados e **verificar e validar** esses modelos. Também toca o **inciso I**, pois formular bem a pergunta vem antes de respondê-la. Entre os conteúdos básicos do **art. 9º, § 1º**, estão em jogo Matemática, Física, Algoritmos e Programação e Metodologia Científica e Tecnológica.

## Teste-se

**1.** Um programa que calcula a trajetória de uma bola ignora o ar. As contas estão perfeitas, mas a bola real cai 8 metros antes. O problema é de verificação ou de validação?

**2.** Se um método tem custo proporcional a $`n^3`$ e leva 1 minuto para 1 000 equações, quanto leva para 10 000?

**3.** Escreva, em palavras, o balanço da bateria do seu celular.

<details>
<summary><b>Ver respostas</b></summary>

**1.** Validação. A equação foi resolvida corretamente, mas o modelo deixou de fora algo que importa.

**2.** O tamanho cresceu 10 vezes, então o custo cresce $`10^3 = 1000`$ vezes: cerca de 1 000 minutos, quase 17 horas.

**3.** Ritmo de mudança da carga = potência que entra pelo carregador − potência consumida por tela, processador e antenas.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 1.1 | A unidade que faltou na sonda | nada |
| 1.2 | O preço de crescer | nada |
| 1.3 | A dedução feita pelo SymPy | nada |
| 1.4 | A conta com unidades | nada |
| 1.5 | O tanque simulado passo a passo | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

← início · [Sumário](../README.md) · [Capítulo 2 →](../capitulo_02-calculadora-de-engenheiro/README.md)
