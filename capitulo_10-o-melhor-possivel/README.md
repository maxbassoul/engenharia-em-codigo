[← Capítulo 9](../capitulo_09-raizes-integrais-e-futuro/README.md) · [Sumário](../README.md) · [Capítulo 11 →](../capitulo_11-quanto-eu-nao-sei/README.md)

# Capítulo 10. O melhor possível

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_10-o-melhor-possivel/capitulo_10.ipynb) &nbsp; [Ver o notebook](./capitulo_10.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Quando existem milhões de alternativas, como encontrar a melhor sem examinar todas?

![À esquerda, a região de planos possíveis tem o melhor plano em um canto, com 20 mesas e 60 cadeiras. À direita, o passo da descida pelo gradiente define se ela é lenta, boa ou se foge](./imagens/aula.png)

## Uma história para começar

As abelhas constroem favos hexagonais. Para dividir uma superfície em partes de mesma área, essa é a forma que gasta menos parede, fato provado matematicamente só em 1999, por Thomas Hales. A natureza levou milhões de anos por tentativa e erro. O engenheiro costuma ter até sexta-feira.

Otimizar é trocar "acho que assim fica bom" por três perguntas precisas: **o que quero melhorar? O que posso mudar? O que não posso violar?** Respondê-las com clareza é a parte difícil. Depois disso, há bons algoritmos.

## Conceitos e definições

| Termo | O que quer dizer | Na oficina de móveis |
|:--|:--|:--|
| **Variável de decisão** | O que está nas suas mãos | Quantas mesas e quantas cadeiras |
| **Função objetivo** | O número a maximizar ou minimizar | O lucro da semana |
| **Restrição** | Limite que não se pode ultrapassar | Madeira e horas disponíveis |
| **Região viável** | Todas as escolhas permitidas | Os planos que cabem na semana |
| **Ótimo local** | O melhor da vizinhança | O vale mais próximo |
| **Ótimo global** | O melhor de todos | O vale mais fundo do mapa |
| **Preço-sombra** | Quanto vale afrouxar um limite em uma unidade | Quanto pagar por uma hora extra |

## As ideias por trás das fórmulas

### 1. O fundo do vale é plano

Se você está no ponto mais baixo, qualquer passo pequeno não desce. Logo, a inclinação ali é zero:

```math
f'(x^{*}) = 0
```

O asterisco é o costume para indicar "o valor ótimo". Isso explica um fato útil: **perto do ótimo, errar um pouco custa quase nada**. Uma lata 2% mais larga que a ideal gasta praticamente o mesmo metal. Assim, dá para arredondar o projeto para uma medida comercial sem culpa.

### 2. Descer na neblina

Sem enxergar o vale, sinta a inclinação sob os pés e dê um passo morro abaixo. É a **descida pelo gradiente**:

```math
x_{\text{novo}} = x - \eta \times (\text{inclinação})
```

A letra $`\eta`$ (eta) é o tamanho do passo, que na inteligência artificial se chama **taxa de aprendizado**. Com muitas variáveis, há uma inclinação para cada uma, e a lista de todas é o **gradiente**. Para $`f(x) = (x-4)^2`$, partindo de 0 com $`\eta = 0{,}25`$, a sequência é 2, 3, 3,5, e a distância até o 4 cai pela metade a cada volta. Com $`\eta`$ pequeno demais, a caminhada não termina. Com $`\eta`$ maior que 1, neste exemplo, você salta para o outro lado do vale, cada vez mais longe. É, no fundo, o mesmo algoritmo que treina as redes neurais do capítulo 19.

### 3. O melhor plano mora em um canto

Uma marcenaria lucra 80 reais por mesa e 60 por cadeira. Cada mesa usa 2 unidades de madeira e 1 hora. Cada cadeira usa 1 de madeira e 1 hora. Há 100 unidades de madeira e 80 horas.

```math
\text{maximizar } 80\,m + 60\,c \quad \text{com} \quad 2m + c \le 100, \quad m + c \le 80
```

As restrições recortam um polígono. Como lucro e limites são "retos", o melhor está sempre em um **vértice**. Basta comparar os cantos:

| Plano | Lucro (reais) |
|:--|--:|
| 50 mesas, 0 cadeira | 4.000 |
| 0 mesa, 80 cadeiras | 4.800 |
| **20 mesas, 60 cadeiras** | **5.200** |

Com milhares de variáveis, o método simplex, criado por George Dantzig em 1947, visita os cantos com inteligência.

### 4. Quanto vale mais um pouco

Com 101 unidades de madeira, o lucro sobe para 5.220 reais. Com 81 horas, sobe para 5.240. Uma hora extra vale até **40 reais**, e uma unidade de madeira, **20**. Esse é o preço-sombra, e ele responde à pergunta que o gerente realmente faz: "onde devo investir?".

### 5. O equilíbrio dos últimos passos

Você tem uma hora para estudar duas matérias. Se o próximo minuto rende mais em física que em química, mude para física. Quando o próximo minuto render igual nas duas, a divisão estará ótima. A mesma regra reparte a demanda elétrica entre usinas, problema chamado de **despacho econômico**: enquanto uma produz o próximo megawatt-hora mais barato, vale transferir carga para ela. No melhor plano, os **custos marginais** (o custo de produzir uma unidade a mais) **se igualam**, exceto nas usinas que já bateram em algum limite.

## Por que o computador entrega absurdos

O otimizador é um gênio da lâmpada: atende ao pedido ao pé da letra. Peça a estrutura mais leve que resista à tensão e ele devolverá barras finas como arame, que entortam. Não foi má vontade. A flambagem não estava na lista de restrições. Todo resultado ótimo é **ótimo para o modelo escrito**. Quando ele parecer bom demais, procure a restrição esquecida.

## Onde isso se usa na prática

- **Agropecuária:** formulação de rações de custo mínimo.
- **Setor elétrico:** decisão de quais usinas ligar a cada hora.
- **Transporte:** rotas de entrega e escalas de tripulação.
- **Projeto mecânico:** peças mais leves para carros e aviões.
- **Embalagens:** redução de material, com ganho econômico e ambiental.

## Erros comuns de quem começa

1. **Otimizar o que é fácil de medir, e não o que importa.** Menor custo inicial pode ser maior custo total.
2. **Parar no primeiro vale.** Reinicie de pontos diferentes.
3. **Esquecer restrições óbvias para humanos.** Não existe meia ponte nem prazo negativo.
4. **Trabalhar no limite sem folga.** O ótimo costuma encostar nas restrições, e o mundo real varia.

## Importância na engenharia e nas DCNs

Projetar é escolher sob limites. A otimização obriga a dizer em voz alta quais são os critérios, e isso torna a decisão discutível e transparente.

O **art. 4º, inciso III**, pede soluções **técnica e economicamente viáveis** e a determinação de parâmetros construtivos e operacionais, o próprio enunciado de um problema de otimização. O **inciso IV** cobre a gestão de recursos e a avaliação de impactos econômicos e ambientais. Administração e Economia, Matemática e Ciências do Ambiente aparecem entre os conteúdos básicos (**art. 9º, § 1º**).

## Teste-se

**1.** Na marcenaria, se sobrassem horas no plano ótimo, quanto valeria uma hora extra?

**2.** Um algoritmo achou o ponto mais baixo partindo de $`x = 2`$. Isso garante o ótimo global?

**3.** Escreva objetivo, variáveis e restrições para a escolha do seu cardápio semanal.

<details>
<summary><b>Ver respostas</b></summary>

**1.** Zero. Recurso que sobra não limita nada, e mais dele não melhora o plano.

**2.** Não. Garante, no máximo, um ótimo local, a menos que a função tenha um único vale.

**3.** Uma possibilidade. Objetivo: menor gasto. Variáveis: quantidade de cada alimento. Restrições: variedade mínima, tempo de preparo disponível e nenhum item a que alguém seja alérgico.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 10.1 | A lata que gasta menos metal | nada |
| 10.2 | Descer a montanha na neblina | nada |
| 10.3 | O que fabricar esta semana | nada |
| 10.4 | Ração de custo mínimo | nada |
| 10.5 | Três usinas, uma cidade | nada |
| 10.6 | O suporte mais leve | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 9](../capitulo_09-raizes-integrais-e-futuro/README.md) · [Sumário](../README.md) · [Capítulo 11 →](../capitulo_11-quanto-eu-nao-sei/README.md)
