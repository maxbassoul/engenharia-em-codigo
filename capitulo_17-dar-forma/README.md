[← Capítulo 16](../capitulo_16-fabrica-que-conversa/README.md) · [Sumário](../README.md) · [Capítulo 18 →](../capitulo_18-ver-e-agarrar/README.md)

# Capítulo 17. Dar forma

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_17-dar-forma/capitulo_17.ipynb) &nbsp; [Ver o notebook](./capitulo_17.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como descrever uma forma, com toda a sua beleza e complicação, usando apenas números?

![À esquerda, uma curva de Bézier comandada por quatro pontos passa por 2, 3 no meio. À direita, a área que falta ao polígono em relação ao círculo cai conforme aumentam os lados](./imagens/aula.png)

## Uma história para começar

Por volta de 1960, a indústria francesa de automóveis tinha um problema de tradução. Os estilistas esculpiam o carro em argila e desenhavam curvas à mão. As máquinas que cortavam os moldes só entendiam números. Dois engenheiros, Paul de Casteljau, na Citroën, e Pierre Bézier, na Renault, chegaram separadamente à mesma solução: descrever uma curva por poucos pontos que a **comandam**, sem precisar estar sobre ela.

As letras que você lê agora são desenhadas com curvas dessa família. A geometria computacional está em toda parte, invisível.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Coordenadas** | Números que localizam um ponto |
| **Transformação** | Regra que leva cada ponto a outro lugar: girar, deslocar, ampliar |
| **Matriz** | Tabela de números que guarda uma transformação |
| **Ponto de controle** | Ponto que atrai a curva |
| **Malha** | Superfície representada por triângulos |
| **Vetor normal** | Seta perpendicular à superfície, que diz para que lado é "fora" |
| **Malha fechada** | Superfície sem buracos na casca, à prova d'água |
| **CAD e CAM** | Projeto e fabricação auxiliados por computador |
| **Corte e aterro** | Terra retirada e terra colocada ao nivelar um terreno |

## As ideias por trás das fórmulas

### 1. Girar é misturar coordenadas

Gire o ponto (3, 1) em 90° no sentido anti-horário. Ele vai para (−1, 3): o que era horizontal virou vertical, e o vertical virou horizontal, com sinal trocado. Para um ângulo qualquer, valem as **equações de rotação no plano**:

```math
x' = x\cos\theta - y\mathrm{sen}\,\theta, \qquad y' = x\mathrm{sen}\,\theta + y\cos\theta
```

Guardando esses quatro coeficientes em uma tabela, mais o deslocamento, qualquer sequência de movimentos vira **uma única tabela**. É assim que um jogo move milhões de pontos por quadro.

E a ordem importa. Dê um passo à frente e vire à direita. Depois volte e faça o contrário. Você termina em lugares diferentes. Matematicamente, o produto de matrizes não é comutativo.

### 2. Curvas feitas de médias

Tome quatro pontos: (0,0), (0,4), (4,4) e (4,0). Ligue-os, marque o meio de cada segmento, ligue os meios, repita até sobrar um ponto. Esse é o **algoritmo de De Casteljau**, e cada passo é uma **interpolação linear**. Você calculou o meio da curva de Bézier usando **apenas médias**:

```math
P_{\text{meio}} = \frac{P_0 + 3P_1 + 3P_2 + P_3}{8} = (2,\ 3)
```

Os pesos 1, 3, 3, 1 são uma linha do triângulo de Pascal. Como a soma deles dividida por 8 dá 1, a curva nunca sai da região cercada pelos pontos. Isso torna o desenho previsível: puxou um ponto, a curva acompanha.

### 3. O mundo em triângulos

Por que triângulos? Porque três pontos sempre estão em um mesmo plano. Quatro podem não estar, como descobre quem senta em uma cadeira bamba. Qualquer superfície pode ser aproximada por triângulos, e o erro cai depressa. Um polígono de 6 lados inscrito em um círculo perde 17,3% da área. Com 12 lados, perde 4,5%. Com 24, 1,1%. Dobrar os lados divide o erro por cerca de 4.

Para o volume, liga-se cada triângulo à origem, formando uma pirâmide de quatro faces, um **tetraedro**, e somam-se os volumes com sinal. As partes que ficam fora do corpo entram uma vez como positivas e outra como negativas, e se cancelam.

### 4. Contar para saber se há furo

Leonhard Euler observou que, em um sólido sem furos, vértices menos arestas mais faces dá sempre 2. No cubo: $`8 - 12 + 6 = 2`$. Com $`g`$ furos de lado a lado, número que se chama **gênero**, vale a **fórmula de Euler-Poincaré**:

```math
V - A + F = 2 - 2g
```

Uma rosca dá zero. É notável: contando peças, sem ver a figura, o computador sabe que a chapa tem um furo. E, se alguma aresta pertence a um só triângulo, a casca está aberta, e a impressora 3D não saberia o que preencher.

![Na casca fechada, cada aresta costura dois triângulos. Na aberta, uma aresta tem só um. Um dado tem zero furo, uma rosquinha tem um e uma xícara tem um](./imagens/casca-e-furos.png)

No desenho, a xícara e a rosquinha têm um furo cada. O da xícara é o da asa, porque o lugar do café não atravessa.

### 5. O morro que tapa o buraco

Para que a terra retirada seja igual à colocada, a altura do platô deve ser a **média** das alturas, a **cota de equilíbrio**. A média é justamente o valor em que as sobras compensam as faltas. Quem erra a cota paga por caminhões. Convém lembrar que terra solta ocupa mais espaço que terra compactada, o chamado empolamento.

### 6. O vento que aperta e que puxa

Onde o ar acelera, a pressão cai, como diz a **equação de Bernoulli**. A pressão de referência do vento, chamada de **pressão dinâmica**, é

```math
q = \tfrac{1}{2}\,\rho\,v^{2}
```

Um vento de 108 km/h (30 m/s) equivale a cerca de 550 Pa, ou 56 kg por metro quadrado. Como a velocidade está ao quadrado, o dobro do vento faz quatro vezes a força. E boa parte do dano em telhados vem da **sucção**, que os arranca para cima.

## Por que aproximar a forma é aceitável

A peça real também não é perfeita: a máquina tem tolerância. Se o erro da malha for menor que o da fabricação, ninguém saberá a diferença. Triângulos demais deixam o arquivo pesado sem ganho nenhum. A pergunta certa é "quão fino **precisa** ser?", e nunca "quão fino pode ser?".

## Onde isso se usa na prática

- **Manufatura:** usinagem, moldes e impressão 3D.
- **Topografia e estradas:** cálculo de terraplenagem.
- **Medicina:** próteses feitas a partir de tomografias.
- **Entretenimento:** animação, jogos e efeitos visuais.
- **Construção civil:** ação do vento em torres, fachadas e coberturas.

## Erros comuns de quem começa

1. **Trocar a ordem das transformações.** Em geral, gira-se primeiro, em torno da origem, e desloca-se depois.
2. **Misturar graus e radianos.** As funções do Python usam radianos.
3. **Exportar a peça na unidade errada.** O arquivo STL não guarda se são milímetros ou polegadas.
4. **Acreditar no modelo ideal até o fim.** O ar sem atrito não prevê os redemoinhos atrás de uma chaminé.

## Importância na engenharia e nas DCNs

Um projeto só vira produto quando a forma pode ser comunicada sem ambiguidade a outra pessoa ou a uma máquina.

**Expressão Gráfica** é conteúdo básico (**art. 9º, § 1º**), junto de Matemática, Física e Fenômenos de Transporte. O **art. 4º, inciso V**, trata da comunicação **gráfica**, e o **inciso III**, da concepção de produtos e componentes. Equilibrar corte e aterro reduz transporte, custo e emissões, o que toca os aspectos ambientais do **art. 3º**. Também é aqui que o **Desenho Universal** ganha corpo: rampas, alças e botões são decisões de forma.

## Teste-se

**1.** Para onde vai o ponto (0, 5) em uma rotação de 90° no sentido anti-horário?

**2.** Uma pirâmide de base quadrada tem quantos vértices, arestas e faces? A fórmula de Euler funciona?

**3.** Um terreno tem quatro quadrados iguais com alturas 10, 12, 13 e 17 m. Em que cota nivelar para não sobrar nem faltar terra?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Para (−5, 0).

**2.** 5 vértices, 8 arestas e 5 faces: $`5 - 8 + 5 = 2`$. Funciona.

**3.** Na média: 13 m, desconsiderando o empolamento. Corta-se 4 m do quarto quadrado e aterram-se 3 e 1 m nos dois primeiros.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 17.1 | Girar e andar, em uma só tabela | nada |
| 17.2 | A curva do capô | nada |
| 17.3 | Um torno que cabe no notebook | nada |
| 17.4 | A peça vai para a impressora 3D | nada |
| 17.5 | Cortar o morro para encher o buraco | nada |
| 17.6 | O vento em volta de uma chaminé | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 16](../capitulo_16-fabrica-que-conversa/README.md) · [Sumário](../README.md) · [Capítulo 18 →](../capitulo_18-ver-e-agarrar/README.md)
