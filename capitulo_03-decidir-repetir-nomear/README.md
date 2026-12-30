[← Capítulo 2](../capitulo_02-calculadora-de-engenheiro/README.md) · [Sumário](../README.md) · [Capítulo 4 →](../capitulo_04-dados-que-contam-historias/README.md)

# Capítulo 3. Decidir, repetir, nomear

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_03-decidir-repetir-nomear/capitulo_03.ipynb) &nbsp; [Ver o notebook](./capitulo_03.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Que três ideias bastam para escrever qualquer programa, de uma geladeira a uma sonda espacial?

![À esquerda, a repetição de um cálculo converge em espiral para 0,7391. À direita, uma geladeira liga em 6 graus e desliga em 3 graus](./imagens/aula.png)

## Uma história para começar

Observe a sua geladeira. Ela faz só três coisas: **decide** se está quente demais, **repete** essa verificação o tempo todo e trata "ligar o compressor" como uma ação com **nome**, sem se importar com o que acontece lá dentro. Decidir, repetir e nomear.

Em 1966, Corrado Böhm e Giuseppe Jacopini mostraram que sequência, decisão e repetição bastam para expressar qualquer cálculo que um computador possa fazer. Dar nomes não acrescenta poder à máquina. Acrescenta poder a nós, que não conseguimos pensar em mil linhas de uma vez.

## Conceitos e definições

| Termo | O que quer dizer | Em Python |
|:--|:--|:--|
| **Condição** | Pergunta cuja resposta é sim ou não | `temperatura > 6` |
| **Decisão** | Escolher um caminho conforme a condição | `if`, `elif`, `else` |
| **Laço** | Repetição de um trecho | `for` (quantidade conhecida), `while` (até algo acontecer) |
| **Função** | Trecho com nome, que recebe dados e devolve um resultado | `def area(raio):` |
| **Estado** | O que o sistema precisa lembrar entre um instante e outro | "o compressor já estava ligado" |
| **Histerese** | Dois limites diferentes para ligar e desligar | liga em 6 °C, desliga em 3 °C |
| **Convergência** | Aproximação progressiva de um valor | a espiral da figura |

## As ideias por trás das fórmulas

### 1. A álgebra do sim e do não

George Boole percebeu, no século XIX, que dá para fazer contas com verdades. Três operações resolvem tudo: **E** ($`\wedge`$, só é verdade se os dois forem), **OU** ($`\vee`$, basta um) e **NÃO** ($`\neg`$, inverte).

Pense na porta de um elevador: ele só anda se a porta estiver fechada **e** houver chamada **e não** houver excesso de peso.

```math
\text{anda} = \text{porta} \wedge \text{chamada} \wedge \neg\,\text{excesso}
```

Com 3 perguntas de sim ou não existem $`2^3 = 8`$ situações. São poucas o bastante para testar **todas**. Esse é um luxo raro em engenharia, e deve ser aproveitado sempre que aparece, sobretudo quando há segurança envolvida.

### 2. Resolver o que não se pode isolar

Tente achar $`x`$ em $`x = \cos x`$. Não há como deixar $`x`$ sozinho de um lado. A saída é chutar, calcular e usar a resposta como novo chute:

```math
x_{\text{novo}} = g(x_{\text{atual}})
```

Partindo de 1, a sequência é 0,5403; 0,8576; 0,6543; 0,7935; 0,7014; 0,7640… e vai fechando em torno de **0,7391**. Chama-se **ponto fixo**, porque o valor que entra é igual ao que sai. O método funciona quando $`g`$ não é íngreme demais perto da solução: cada volta encolhe o erro, e o **teorema do ponto fixo**, de Stefan Banach, garante a chegada. Se for íngreme, o erro cresce e a espiral abre.

### 3. O algoritmo mais antigo ainda em uso

Para o maior divisor comum de 84 e 36, divida e fique com o resto: 84 = 2 × 36 + **12**. Depois, 36 = 3 × 12 + **0**. Sobrou zero, então a resposta é 12. Funciona porque quem divide 84 e 36 também divide o resto da divisão de um pelo outro. O problema encolhe sem mudar de resposta, e essa é uma das estratégias mais férteis da computação.

### 4. Potências que surpreendem

Para uma mesma vazão, com o atrito aproximadamente constante, a pressão perdida em um tubo, dada pela **equação de Darcy-Weisbach**, varia com o diâmetro assim:

```math
\Delta p \propto \frac{1}{D^{5}}
```

Metade do diâmetro significa $`2^5 = 32`$ vezes mais perda. A economia na compra do tubo reaparece, multiplicada, na conta de energia.

## Por que dois limites são melhores que um

Se a geladeira ligasse e desligasse exatamente em 4 °C, qualquer oscilação de um centésimo de grau faria o compressor bater sem parar, e partidas frequentes desgastam o motor. A histerese cria uma faixa em que **a resposta depende do passado**: em 5 °C, o compressor continua fazendo o que já fazia. Para isso, o sistema precisa de memória, e é aí que entra a ideia de estado.

## Onde isso se usa na prática

- **Automação industrial:** partida e parada de motores com intertravamento de segurança.
- **Hidráulica:** escolha do diâmetro econômico de tubulações.
- **Mecânica:** definição do número de dentes de engrenagens para distribuir o desgaste.
- **Climatização:** termostatos de ar-condicionado, estufas e chocadeiras.
- **Criptografia:** o algoritmo de Euclides participa da geração de chaves do sistema RSA.

## Erros comuns de quem começa

1. **Laço sem saída.** Todo `while` precisa de um limite de voltas, para o caso de não convergir.
2. **Trocar E por OU em condições de segurança.** Monte a tabela completa de situações.
3. **Funções que fazem de tudo.** Se o nome precisa de "e", talvez sejam duas funções.
4. **Achar que "rodou" é o mesmo que "está certo".** Escreva testes, principalmente para entradas inválidas.

## Importância na engenharia e nas DCNs

Decompor um problema grande em partes com nome e contrato é a habilidade que permite a cem pessoas projetar o mesmo avião.

**Algoritmos e Programação** é conteúdo básico obrigatório para todas as engenharias (**art. 9º, § 1º**), acompanhado aqui de Matemática, Fenômenos de Transporte e Eletricidade. A lógica de segurança liga-se ao **art. 4º, inciso III**, que trata de projetar sistemas e componentes, e a escolha do tubo pelo custo anual atende à exigência de soluções técnica e **economicamente** viáveis, prevista no mesmo inciso.

## Teste-se

**1.** Um sistema tem 5 sensores de sim ou não. Quantas situações existem?

**2.** Calcule o maior divisor comum de 60 e 61 pelo método de Euclides. O que isso diz sobre engrenagens com esses números de dentes?

**3.** Um alarme de incêndio deve soar se houver fumaça ou calor, a menos que esteja em manutenção. Escreva a expressão lógica.

<details>
<summary><b>Ver respostas</b></summary>

**1.** $`2^5 = 32`$.

**2.** 61 = 1 × 60 + 1 e 60 = 60 × 1 + 0. O resultado é 1: os números não têm divisor comum, e cada dente encontra todos os outros antes de repetir um par.

**3.** $`(\text{fumaça} \vee \text{calor}) \wedge \neg\,\text{manutenção}`$.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 3.1 | Todas as situações de um comando de motor | nada |
| 3.2 | Fator de atrito, laminar e turbulento | nada |
| 3.3 | O custo anual do atrito | Código 3.2 |
| 3.4 | Dentes que se reencontram | nada |
| 3.5 | Um termostato com histerese | nada |
| 3.6 | Cinco motivos para confiar | Código 3.2 e Código 3.4 |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 2](../capitulo_02-calculadora-de-engenheiro/README.md) · [Sumário](../README.md) · [Capítulo 4 →](../capitulo_04-dados-que-contam-historias/README.md)
