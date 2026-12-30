[← Capítulo 20](../capitulo_20-conversar-com-a-maquina/README.md) · [Sumário](../README.md) · [Respostas →](../respostas/README.md)

# Capítulo 21. O gêmeo digital

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_21-gemeo-digital/capitulo_21.ipynb) &nbsp; [Ver o notebook](./capitulo_21.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como manter, dentro do computador, uma cópia viva de um equipamento, que erre junto com ele e aprenda com cada medida?

![À esquerda, o ciclo do gêmeo digital, com medidas indo e previsões voltando. À direita, a fusão do modelo, 100 mais ou menos 2, com o sensor, 105 mais ou menos 1, resulta em 104 mais ou menos 0,9](./imagens/aula.png)

## Uma história para começar

Em abril de 1970, um tanque de oxigênio explodiu na nave Apollo 13, a mais de 300 mil quilômetros da Terra. Ninguém podia ir até lá. Em Houston, engenheiros e astronautas usaram simuladores ajustados às condições da nave para testar procedimentos antes de transmiti-los à tripulação, que voltou viva.

Aquilo ainda não se chamava gêmeo digital, e já continha a ideia: um modelo que **acompanha** o objeto real e permite experimentar sem arriscar. Um modelo comum é uma fotografia do projeto. O gêmeo é uma videochamada.

Este capítulo reúne o que veio antes: o balanço do capítulo 1, os passos numéricos do 9, a incerteza do 11, o controle do 15, a comunicação do 16 e o olhar desconfiado do 19.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Gêmeo digital** | Modelo ligado a um objeto real por dados que chegam continuamente |
| **Calibração** | Ajuste dos parâmetros até o modelo reproduzir as medidas |
| **Identificabilidade** | Possibilidade de descobrir um parâmetro com os dados disponíveis |
| **Estado** | O que descreve o sistema agora: nível, temperatura |
| **Filtro de Kalman** | Regra que combina previsão e medida conforme a confiança em cada uma |
| **Ganho** | Peso dado à medida, entre 0 e 1 |
| **Resíduo** | Medida menos previsão: a surpresa |
| **Degradação elegante** | Continuar funcionando, com aviso, quando parte falha |

## As ideias por trás das fórmulas

### 1. Ensinar o modelo a ser aquele equipamento

O projeto descreve um tanque genérico. O tanque real tem sujeira, folga e desgaste. Calibrar é girar os botões do modelo até que a curva calculada passe pelos pontos medidos, minimizando a soma dos **quadrados** das diferenças. O quadrado evita que erros positivos e negativos se cancelem e castiga mais os grandes. É o método dos **mínimos quadrados**, e a soma que se quer diminuir se chama **função objetivo**.

![Fluxograma da calibração. Um palpite vai ao modelo, a curva é comparada com as medidas e, enquanto o erro puder cair, o programa muda k e Q um pouco e repete](./imagens/busca-dos-numeros.png)

O fluxograma mostra a busca. No desenho, $`k`$ representa o furo, e $`Q`$, a vazão da bomba.

Mas nem todo ensaio ensina. Se o tanque está parado em equilíbrio, com entrada igual à saída, uma bomba forte com furo grande explica os dados tão bem quanto uma bomba fraca com furo pequeno. Só se descobre a **razão** entre eles. É como saber que duas pessoas têm juntas 50 anos: falta uma equação. Para aprender sobre um sistema, é preciso **perturbá-lo**.

### 2. Duas opiniões, uma decisão

O modelo prevê nível de 100 cm, com dúvida de ±2. O sensor diz 105, com dúvida de ±1. Em quem acreditar? Nos dois, com pesos. A incerteza ao quadrado chama-se variância: 4 para o modelo e 1 para o sensor. O **ganho de Kalman** é

```math
K = \frac{\text{variância do modelo}}{\text{variância do modelo} + \text{variância do sensor}} = \frac{4}{4+1} = 0{,}8
```

A diferença entre a medida e a previsão se chama **inovação**. A nova estimativa parte da previsão e anda 80% dessa distância em direção à medida:

```math
100 + 0{,}8 \times (105 - 100) = 104
```

E a nova variância é $`(1 - 0{,}8) \times 4 = 0{,}8`$, uma dúvida de ±0,9. Repare no detalhe mais bonito: a combinação é **melhor que a melhor das duas fontes**. Mesmo uma opinião fraca, se for honesta sobre a própria fraqueza, acrescenta informação. Rudolf Kalman publicou essa regra em 1960, e ela foi usada na navegação das missões Apollo. Hoje está no GPS do seu celular.

### 3. A surpresa como sensor

Se o modelo está certo, os resíduos se espalham em torno de zero. Se de repente ficam **sempre** negativos, algo que o modelo desconhece está acontecendo. Um tanque que insiste em ficar abaixo do previsto está perdendo água. Sem comprar um medidor de vazamento, o gêmeo estima a fuga. Chama-se **sensor virtual**, e o truque de pôr a fuga na lista do que se estima é o **aumento de estado**.

### 4. Ensaiar o futuro

Posso desligar a bomba por alguns minutos? Em vez de uma previsão, simulam-se milhares, cada uma com valores sorteados dentro das dúvidas conhecidas, e conta-se em quantas algo dá errado. É a **estimativa por Monte Carlo**, do capítulo 11:

```math
\text{risco} \approx \frac{\text{casos ruins}}{\text{casos simulados}}
```

Com 5 000 simulações e risco de 5%, a própria estimativa tem dúvida de uns 0,3 ponto percentual. Se isso for pouco para decidir, simule mais. A resposta deixa de ser "vai dar" e passa a ser "dá em 95% dos casos". A decisão melhora quando o risco tem número.

## Por que o gêmeo precisa saber quando está cego

Se o cabo do sensor se solta, o gêmeo pode continuar calculando, só que a dúvida **cresce** a cada segundo sem medida. Um bom gêmeo mostra essa faixa aumentando e avisa. Um gêmeo ruim exibe um número firme e desatualizado. O segundo é mais perigoso que não ter gêmeo, porque transmite confiança sem fundamento.

Pelo mesmo motivo, leituras absurdas devem ser recusadas: se a surpresa é muito maior que a dúvida combinada, provavelmente o erro é do sensor. Recusar e **registrar** a recusa.

## Onde isso se usa na prática

- **Aviação:** acompanhamento individual do desgaste de cada turbina.
- **Energia:** parques eólicos operados e mantidos com apoio de modelos.
- **Saneamento:** detecção de vazamentos em redes de água.
- **Manufatura:** teste de mudanças na linha antes de parar a produção.
- **Saúde:** pesquisas com modelos personalizados do coração.

## Erros comuns de quem começa

1. **Chamar um desenho em 3D de gêmeo digital.** Sem dados chegando, é uma maquete.
2. **Modelar tudo.** Comece pela decisão que o gêmeo deve apoiar e inclua só o que a afeta.
3. **Declarar o sensor perfeito.** O filtro acreditará nele até no erro.
4. **Calibrar uma vez e esquecer.** O equipamento envelhece, e o modelo precisa envelhecer junto.

## Importância na engenharia e nas DCNs

O gêmeo digital é um exercício de síntese: física, matemática, estatística, programação, comunicação e responsabilidade em um só projeto.

É a mesma síntese que as DCNs buscam ao estimular atividades que **integrem** teoria e prática, e ao tornar obrigatório o Projeto Final de Curso (**art. 6º**). No **art. 4º**, reúnem-se o **inciso II** (modelar, prever e validar), o **III** (conceber sistemas), o **IV** (supervisionar e controlar) e o **V** (comunicar, inclusive a incerteza). Entre os conteúdos básicos, encontram-se Matemática, Física, Estatística, Fenômenos de Transporte e Algoritmos e Programação (**art. 9º, § 1º**).

## Teste-se

**1.** O modelo diz 50 com variância 1, e o sensor diz 60 com variância 9. Qual é a estimativa combinada?

**2.** O que acontece com o ganho se o sensor for péssimo? E se for perfeito?

**3.** Pense em um equipamento da sua casa. Que decisão um gêmeo digital dele ajudaria a tomar, e que medida mínima seria necessária?

<details>
<summary><b>Ver respostas</b></summary>

**1.** $`K = 1/(1+9) = 0{,}1`$. A estimativa é $`50 + 0{,}1 \times 10 = 51`$. O modelo, mais confiável, domina.

**2.** Com sensor péssimo, a variância dele é enorme e o ganho vai a zero: ignora-se a medida. Com sensor perfeito, a variância é zero e o ganho vale 1: aceita-se a medida por inteiro.

**3.** Exemplo: a geladeira. Decisão: chamar a manutenção antes que os alimentos se percam. Medidas mínimas: temperatura interna e consumo de energia. Se o consumo sobe para manter a mesma temperatura, algo piorou.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 21.1 | O primeiro retrato do tanque | nada |
| 21.2 | O tanque de verdade corrige o do papel | nada |
| 21.3 | Metade cálculo, metade medida | nada |
| 21.4 | O vazamento que ninguém vê | nada |
| 21.5 | Cinco mil futuros antes de desligar a bomba | nada |
| 21.6 | Um dia de trabalho do gêmeo | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 20](../capitulo_20-conversar-com-a-maquina/README.md) · [Sumário](../README.md) · [Respostas →](../respostas/README.md)
