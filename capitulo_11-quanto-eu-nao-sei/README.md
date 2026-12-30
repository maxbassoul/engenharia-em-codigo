[← Capítulo 10](../capitulo_10-o-melhor-possivel/README.md) · [Sumário](../README.md) · [Capítulo 12 →](../capitulo_12-dividir-para-sustentar/README.md)

# Capítulo 11. Quanto eu não sei

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_11-quanto-eu-nao-sei/capitulo_11.ipynb) &nbsp; [Ver o notebook](./capitulo_11.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Por que uma medida sem margem de dúvida diz menos do que uma medida que confessa a própria ignorância?

![À esquerda, vinte intervalos de confiança simulados, um deles sem o valor real. À direita, um triângulo retângulo mostra que tolerâncias 3 e 4 se combinam em 5](./imagens/aula.png)

## Uma história para começar

Uma senhora afirmava distinguir, pelo sabor, se o leite tinha sido colocado antes ou depois do chá. Em vez de rir, o estatístico Ronald Fisher propôs um teste: oito xícaras, quatro de cada tipo, em ordem sorteada. Ela deveria apontar quais eram as quatro. Quem chuta tem 1 chance em 70 de acertar todas, ou 1,4%.

Dessa conversa, publicada em 1935, sai uma ideia central: antes de se impressionar com um resultado, pergunte **com que frequência o acaso faria a mesma coisa**.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Variabilidade** | O fato de medidas repetidas não serem idênticas |
| **Desvio-padrão ($`s`$)** | Distância típica de cada medida até a média |
| **Erro-padrão** | Distância típica da **média** até o valor verdadeiro |
| **Incerteza** | Faixa em que se acredita estar o valor, com certo nível de confiança |
| **Exatidão** | Proximidade do valor verdadeiro |
| **Precisão** | Proximidade das medidas entre si |
| **Tolerância** | Variação que o projeto aceita |
| **Valor-p** | Frequência com que o acaso produziria algo tão extremo, se não houvesse efeito |

Exatidão e precisão se separam bem em um alvo: tiros agrupados no canto são precisos e inexatos. Repetir a medida melhora a precisão da média. Não corrige um instrumento descalibrado.

## As ideias por trás das fórmulas

### 1. O que ganho ao repetir

O **erro-padrão da média** diz quanto a repetição ajuda:

```math
\text{erro-padrão} = \frac{s}{\sqrt{n}}
```

A raiz é uma má notícia para o orçamento: para reduzir a dúvida **pela metade**, são necessárias **quatro** vezes mais medidas. Para dividi-la por dez, cem vezes mais. Em algum momento, comprar um instrumento melhor sai mais barato que repetir.

### 2. O intervalo de confiança

Mediu-se uma peça cinco vezes: 10,1; 9,9; 10,0; 10,2; 9,8 mm. A média é 10,0, o desvio-padrão é 0,158 e o erro-padrão é 0,071. Com poucas medidas, o próprio desvio é mal conhecido, e a distribuição de Student compensa com um multiplicador maior, 2,78 neste caso. Ele depende dos **graus de liberdade**, que são as medidas menos 1, aqui 4. O resultado é o **intervalo de confiança com a distribuição t de Student**:

```math
10{,}0 \pm 2{,}78 \times 0{,}071 = 10{,}0 \pm 0{,}2 \ \text{mm}
```

O que significam os 95%? Que, repetindo o procedimento muitas vezes, cerca de 95 em cada 100 intervalos conteriam o valor real. Na figura, vinte experimentos simulados mostram isso, e em média um em cada vinte falha.

### 3. Dúvidas se combinam em triângulo

Duas peças encaixadas têm tolerâncias de 3 e 4 centésimos. No pior caso, o conjunto varia 7. Mas é raro que ambas errem ao máximo e para o mesmo lado. Quando os erros são independentes, eles se combinam como os lados de um triângulo retângulo. É a **soma quadrática de tolerâncias**, ou RSS (do inglês *root sum of squares*, raiz da soma dos quadrados):

```math
T = \sqrt{3^{2} + 4^{2}} = 5
```

Uma consequência prática: a maior parcela domina. Se as dúvidas são 10 e 1, o total é 10,05. Melhorar a menor é perda de tempo.

### 4. Expoentes ampliam a dúvida

O volume de um cubo é $`L^3`$. Um erro de 2% no lado vira aproximadamente $`3 \times 2\% = 6\%`$ no volume. A regra geral, parte da **lei de propagação de incertezas**, é multiplicar o erro relativo pelo expoente. Descubra qual medida entra com o maior expoente e capriche nela.

### 5. Sortear em vez de deduzir

Quando a conta fica difícil, sorteie. Gere milhares de casos com valores dentro das dúvidas conhecidas, calcule o resultado de cada um e observe o espalhamento. É o **método de Monte Carlo**, que deve o nome ao cassino e nasceu nos anos 1940, em Los Alamos.

## Por que o sino aparece em toda parte

A soma de muitos pequenos acasos independentes tende a formar uma curva em sino, seja qual for o formato de cada um. É o **teorema central do limite**. A estatura de uma pessoa ou o peso de um pacote resultam de muitas pequenas influências somadas. O sino, porém, não é lei universal: renda, tamanho de cidades e intensidade de terremotos seguem outras formas, com extremos muito mais frequentes.

## Onde isso se usa na prática

- **Metrologia:** certificados de calibração sempre informam a incerteza.
- **Manufatura:** cartas de controle avisam que a máquina mudou antes que surjam peças ruins.
- **Construção civil:** o concreto é aceito com base na resistência característica de amostras.
- **Saúde:** ensaios clínicos separam o efeito do remédio da sorte.
- **Projetos:** estimativas honestas de prazo são faixas, e não datas.

## Erros comuns de quem começa

1. **Escrever 9,8137 m/s² com um cronômetro de mão.** Os algarismos precisam combinar com a dúvida.
2. **Ler o valor-p como "chance de a hipótese ser falsa".** Ele supõe que não há efeito e mede o espanto diante dos dados.
3. **Repetir a análise até dar certo.** Em vinte tentativas, uma "descoberta" a 5% é esperada por acaso.
4. **Confundir diferença significativa com diferença importante.** Com amostra enorme, até o irrelevante fica significativo.

## Importância na engenharia e nas DCNs

Coeficientes de segurança existem porque há incerteza. Conhecê-la permite dimensioná-los com critério, sem desperdício e sem risco.

**Estatística** é conteúdo básico obrigatório (**art. 9º, § 1º**), junto de Metodologia Científica e Tecnológica e Física. O **art. 4º, inciso II**, cita de modo expresso ferramentas **estatísticas** e a validação por experimentação. Declarar o que não se sabe é ainda uma obrigação ética, ligada ao **inciso VII**: quem recebe um laudo tem o direito de conhecer a margem.

## Teste-se

**1.** Dez medidas deram erro-padrão de 0,6 mm. Quantas são necessárias para chegar a 0,2 mm?

**2.** A área de um círculo é calculada a partir do diâmetro, medido com 1% de erro. Qual é o erro relativo da área?

**3.** Um termômetro marca sempre 2 °C a mais, com variação mínima. Ele é preciso? É exato? A média de mil leituras resolve?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Dividir por 3 exige $`3^2 = 9`$ vezes mais: 90 medidas.

**2.** O diâmetro entra ao quadrado: cerca de 2%.

**3.** É preciso e não é exato. A média não resolve, porque o erro é sempre para o mesmo lado. É preciso calibrar.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 11.1 | Dez medidas de um eixo | nada |
| 11.2 | Dados que viram sino | nada |
| 11.3 | Quatro placas empilhadas | nada |
| 11.4 | A gravidade com um barbante | nada |
| 11.5 | A carta que avisa antes | nada |
| 11.6 | Fornecedor novo ou sorte? | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 10](../capitulo_10-o-melhor-possivel/README.md) · [Sumário](../README.md) · [Capítulo 12 →](../capitulo_12-dividir-para-sustentar/README.md)
