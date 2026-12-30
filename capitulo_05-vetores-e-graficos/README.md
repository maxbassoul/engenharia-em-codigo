[← Capítulo 4](../capitulo_04-dados-que-contam-historias/README.md) · [Sumário](../README.md) · [Capítulo 6 →](../capitulo_06-prova-simbolica/README.md)

# Capítulo 5. Vetores e gráficos

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_05-vetores-e-graficos/capitulo_05.ipynb) &nbsp; [Ver o notebook](./capitulo_05.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Por que um desenho bem feito mostra em um segundo o que uma tabela esconde por horas?

![À esquerda, amostras de um som de 900 hertz parecem um som de 100 hertz. À direita, as barras 50 e 52 parecem ter razão 3 quando o eixo começa em 49](./imagens/aula.png)

## Uma história para começar

Em 1854, Londres enfrentava um surto de cólera. O médico John Snow marcou em um mapa a casa de cada vítima, e as marcas se amontoaram ao redor de uma bomba de água na Broad Street. A lista de endereços já existia. O padrão só apareceu quando virou **desenho**.

Nossos olhos são excelentes para perceber alinhamento, agrupamento e exceção, e péssimos para comparar colunas de números. O gráfico traduz os dados para a língua que o cérebro fala melhor. Como toda tradução, pode ser fiel ou mentirosa.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Vetor** | Lista ordenada de números do mesmo tipo, tratada como uma coisa só |
| **Vetorização** | Aplicar uma operação à lista inteira, sem escrever o laço |
| **Malha** | Conjunto de pontos em que uma grandeza é calculada, como os quadradinhos de um mapa |
| **Correlação** | Medida de quanto duas grandezas variam juntas, em linha reta |
| **Amostragem** | Medição de um sinal contínuo em instantes separados |
| **Frequência** | Quantas vezes algo se repete por segundo, em hertz (Hz) |
| **Espectro** | Lista das frequências presentes em um sinal, com a força de cada uma |
| **Ruído** | Variação que não interessa à pergunta |

## As ideias por trás das fórmulas

### 1. Correlação: caminhar juntos

O **coeficiente de correlação de Pearson**, $`r`$, vai de −1 a 1. Perto de 1, quando uma grandeza sobe, a outra sobe na mesma proporção. Perto de −1, uma sobe e a outra desce. Perto de 0, não há relação **em linha reta**, o que não impede que exista outra. A conta multiplica os desvios de cada ponto em relação às médias:

```math
r = \frac{\text{soma de } (\text{desvio de } x)(\text{desvio de } y)}{\text{fator que ajusta a escala entre } -1 \text{ e } 1}
```

Se os dois desvios têm o mesmo sinal, o produto é positivo e puxa $`r`$ para cima. Correlação também não prova causa: vendas de sorvete e afogamentos sobem juntos porque ambos dependem do verão.

### 2. Quantas fotos por segundo são suficientes?

Para enxergar uma oscilação, é preciso medi-la mais de duas vezes por ciclo. É o **critério de Nyquist**:

```math
f_{\text{amostragem}} > 2\, f_{\text{máxima do sinal}}
```

Quando essa regra é violada, o sinal não some. Ele **aparece disfarçado**. Um som de 900 Hz medido mil vezes por segundo produz os mesmos pontos de um som de 100 Hz, como mostra a figura: $`\lvert 900 - 1000 \rvert = 100`$. Não há programa que desfaça o engano depois, porque a informação se perdeu na medição. O áudio de CD usa 44 100 amostras por segundo porque o ouvido humano alcança cerca de 20 000 Hz.

### 3. Separar as notas de um acorde

Joseph Fourier mostrou, ao estudar o calor, que sinais complicados podem ser escritos como somas de ondas simples. A transformada de Fourier faz o caminho inverso e descobre quais ondas compõem o sinal. Para cada frequência, ela "sobrepõe" uma onda de teste ao sinal: se combinam, a soma é grande. Se não, os acertos e erros se cancelam.

![Uma onda torta é a soma de uma onda lenta e forte com uma rápida e fraca. A transformada separa as duas e mostra uma barra para cada uma](./imagens/soma-de-ondas.png)

No desenho, a curva de cima é a soma das duas de baixo. À direita, cada onda virou uma barra: a posição diz a rapidez, e a altura, a força.

Há um limite de nitidez: com $`T`$ segundos de gravação, só dá para distinguir frequências separadas por pelo menos

```math
\Delta f = \frac{1}{T}
```

Gravou 2 segundos? Separa meio hertz. Quer mais detalhe, grave por mais tempo. Quando a gravação corta a onda no meio de um ciclo, cada pico se espalha pelos vizinhos, o que se chama **vazamento espectral**.

### 4. Cada ponto é a média dos vizinhos

Quando uma chapa chega ao equilíbrio térmico, nenhum ponto interno pode estar mais quente que todos os vizinhos: se estivesse, perderia calor até deixar de estar. O equilíbrio equivale a cada ponto ter a média dos que o cercam. Repetir essa média até nada mudar resolve a chamada **equação de Laplace**, que também descreve tensões elétricas e o fluxo de água no solo.

## Por que o eixo do gráfico é uma questão de honestidade

Compare 50 e 52. A diferença é de 4%. Com o eixo cortado em 49, uma barra fica três vezes mais alta que a outra. Nenhum número foi falsificado, e mesmo assim o leitor sai enganado. Em **barras**, o olho compara comprimentos, e por isso o eixo deve partir do zero. Em **linhas**, o olho compara inclinações, e cortar o eixo pode ser legítimo, desde que esteja claro.

## Onde isso se usa na prática

- **Manutenção preditiva:** identificar rolamentos defeituosos pelo espectro da vibração.
- **Medicina:** separar batimentos e respiração em um mesmo sinal.
- **Telecomunicações:** dividir o ar entre emissoras, cada uma em sua faixa.
- **Projeto térmico:** mapear pontos quentes em placas eletrônicas.
- **Comunicação técnica:** relatórios, painéis e apresentações para quem decide.

## Erros comuns de quem começa

1. **Confiar na correlação sem olhar o desenho.** Curvas, grupos e um único ponto extremo podem gerar o mesmo $`r`$.
2. **Medir devagar demais.** O filtro contra disfarces precisa vir antes da medição.
3. **Gráfico sem unidade no eixo.** É um número sem unidade em escala maior.
4. **Colorir por enfeite.** Cor deve carregar informação.

## Importância na engenharia e nas DCNs

Um engenheiro convence com argumentos, e o gráfico é o argumento mais lido de qualquer relatório.

O **art. 4º, inciso V**, das DCNs trata justamente de comunicar-se de forma escrita, oral e **gráfica**. O **inciso II** aparece na análise de fenômenos com ferramentas computacionais, e **Expressão Gráfica**, Estatística, Física e Matemática figuram entre os conteúdos básicos do **art. 9º, § 1º**. Mostrar dados com honestidade também é parte da conduta ética de que trata o **inciso VII**.

## Teste-se

**1.** Um motor vibra em até 400 Hz. Qual é a menor taxa de amostragem aceitável, em teoria?

**2.** Você precisa separar vibrações de 59,8 e 60,0 Hz. Quanto tempo precisa gravar?

**3.** Uma manchete diz "vendas disparam", com barras de 98 e 101 em um eixo que começa em 97. Quantas vezes maior parece a segunda barra?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Mais de 800 amostras por segundo. Na prática, usa-se uma folga generosa, 1 000 ou mais.

**2.** A diferença é 0,2 Hz, então $`T = 1/0{,}2 = 5`$ segundos, no mínimo.

**3.** (101 − 97) / (98 − 97) = 4 vezes, para um aumento real de cerca de 3%.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 5.1 | Quatro tabelas, os mesmos números | nada |
| 5.2 | A velocidade dentro do tubo | nada |
| 5.3 | Um sinal de 60 hertz disfarçado de 10 | nada |
| 5.4 | O defeito escondido na vibração | nada |
| 5.5 | O mapa de temperatura de uma placa | nada |
| 5.6 | O mesmo dado, duas histórias | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 4](../capitulo_04-dados-que-contam-historias/README.md) · [Sumário](../README.md) · [Capítulo 6 →](../capitulo_06-prova-simbolica/README.md)
