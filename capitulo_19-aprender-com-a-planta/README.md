[← Capítulo 18](../capitulo_18-ver-e-agarrar/README.md) · [Sumário](../README.md) · [Capítulo 20 →](../capitulo_20-conversar-com-a-maquina/README.md)

# Capítulo 19. Aprender com a planta

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_19-aprender-com-a-planta/capitulo_19.ipynb) &nbsp; [Ver o notebook](./capitulo_19.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** O que significa dizer que uma máquina "aprendeu", e quando se deve acreditar nela?

![À esquerda, a curva logística transforma nota em chance. À direita, em mil máquinas com dez defeitos, os cinquenta alarmes falsos superam os verdadeiros](./imagens/aula.png)

## Uma história para começar

Um mecânico experiente encosta a chave de fenda no motor, a outra ponta no ouvido, e diz: "é o rolamento de trás". Peça a regra, e ele hesita. Não aprendeu com regras, e sim com milhares de motores.

Aprendizado de máquina é a tentativa de fazer o mesmo com números: em vez de escrever a regra, mostram-se exemplos, e o programa ajusta os próprios coeficientes até acertar. A técnica é poderosa e tem um ponto fraco evidente: ela aprende **o que os exemplos ensinam**, inclusive o que ninguém queria ensinar.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Modelo** | Fórmula com coeficientes ajustáveis |
| **Treino** | Ajuste dos coeficientes a partir de exemplos |
| **Atributo** | Cada característica medida: vibração, temperatura |
| **Rótulo** | A resposta certa de cada exemplo |
| **Generalizar** | Acertar em casos nunca vistos |
| **Sobreajuste** | Decorar os exemplos e fracassar nos novos |
| **Vazamento** | Informação da prova que escapa para o treino |
| **Falso positivo e falso negativo** | Alarme à toa e defeito não percebido |
| **Vida útil remanescente** | Estimativa do tempo até a falha (em inglês, *remaining useful life*, ou RUL) |

## As ideias por trás das fórmulas

### 1. De uma nota a uma chance

O modelo soma pontos: tanto pela vibração, tanto pelo calor. A soma pode ser qualquer número. Para virar probabilidade, passa pela **função logística**, ou **sigmoide**, que espreme tudo entre 0 e 1:

```math
p = \frac{1}{1 + e^{-z}}
```

Nota 0 vira 50%. Nota 2 vira 88%. Nota −2 vira 12%. A curva é íngreme no meio, onde há dúvida, e achatada nas pontas, onde um ponto a mais não muda a convicção.

### 2. Aprender é descer a montanha dos erros

Defina uma medida do erro, calcule para que lado ela diminui e dê um passo. É a descida pelo gradiente, do capítulo 10, e o tamanho do passo se chama **taxa de aprendizado**. Em uma rede neural, a mesma ideia se aplica a milhares de coeficientes, e a **retropropagação** distribui a culpa: começa no erro da saída e caminha para trás, perguntando a cada peso "quanto você contribuiu para isso?". O nome assusta. A ferramenta é a regra da cadeia do cálculo.

### 3. A decisão não é do modelo, é do custo

Com 30% de chance de defeito, paro a máquina? Depende. Se parar custa 1.000 reais e a quebra custa 9.000, vale parar sempre que a chance superar o **limiar de custo mínimo**:

```math
p^{*} = \frac{1000}{1000 + 9000} = 10\%
```

Usar 50% por hábito seria um erro caro. O modelo informa a chance, e o **engenheiro** define o corte, com base nas consequências.

### 4. O paradoxo do alarme bom

Um detector acerta 95% das máquinas defeituosas e dá alarme falso em 5% das sãs. Tocou. Qual é a chance de haver defeito? Se 1% das máquinas têm defeito, em 1 000 há 10 defeituosas (umas 9,5 detectadas) e 990 sãs (umas 49,5 com alarme falso):

```math
\frac{9{,}5}{9{,}5 + 49{,}5} \approx 16\%
```

De cada seis alarmes, cinco são falsos, embora o detector seja bom. Quando o defeito é **raro**, até um erro pequeno sobre muitas máquinas sãs produz uma multidão. Os 16% são a **precisão** do alarme, também chamada de valor preditivo positivo, e o susto é o **paradoxo da taxa base**. Este cálculo, conhecido como teorema de Bayes, deveria acompanhar todo painel de alarmes.

### 5. Somar pequenas suspeitas

Um sensor que se desvia aos poucos nunca parece errado em uma leitura isolada. A **soma acumulada**, ou **CUSUM**, guarda cada pequena desconfiança. Se o erro vai ora para um lado, ora para outro, as parcelas se compensam. Se vai sempre para o mesmo, a soma dispara. É como notar que um amigo chega sempre cinco minutos atrasado: cada vez, nada. Em vinte vezes, um padrão.

### 6. Crescimento que engana

Quando a vibração cresce 5% ao dia, dobra a cada $`\ln 2 / 0{,}05 \approx 14`$ dias (em regime contínuo). Fica semanas parecendo inofensiva e depois escapa. O logaritmo transforma essa curva em reta, e uma reta se prolonga até o limite para estimar o dia da falha. Com poucos pontos, a reta pode girar bastante, e por isso a resposta honesta é uma **faixa** de dias.

## Por que a prova precisa ser com máquinas inéditas

Imagine decorar as respostas de um simulado e receber na prova as mesmas questões. A nota seria alta e não diria nada. Se dez gravações da mesma máquina se dividem entre treino e teste, o modelo pode reconhecer **a máquina**, e não o defeito. A separação deve seguir a pergunta do mundo real: se ele vai trabalhar em equipamentos novos, precisa ser avaliado em equipamentos novos.

## Onde isso se usa na prática

- **Manutenção preditiva:** trocar a peça na hora certa, nem cedo nem tarde.
- **Qualidade:** detectar defeitos em tecidos, vidros e placas eletrônicas.
- **Energia:** prever consumo e geração solar.
- **Saúde:** triagem de exames, com decisão final do profissional.
- **Finanças e segurança:** detecção de fraudes, um caso clássico de evento raro.

## Erros comuns de quem começa

1. **Comemorar 99% de acerto.** Se só 1% das máquinas falha, dizer sempre "está boa" também acerta 99%.
2. **Escolher o modelo mais complicado primeiro.** Comece pelo simples, para saber se o complexo compensa.
3. **Esquecer que a planta muda.** Modelos envelhecem e precisam ser reavaliados.
4. **Ler correlação como causa.** O modelo encontra padrões, não explicações.

## Importância na engenharia e nas DCNs

O engenheiro que usa aprendizado de máquina responde pelas decisões que ele alimenta. Entender o que há dentro da caixa faz parte da responsabilidade.

O **art. 4º, inciso II**, pede modelos **estatísticos e computacionais** com validação, e a separação correta entre treino e teste é a forma que ela assume aqui. O **art. 3º** descreve um egresso apto a pesquisar, adaptar e utilizar **novas tecnologias**, e o **inciso VIII** do art. 4º, a aprender continuamente. Estatística, Matemática, Algoritmos e Programação e Informática são os conteúdos básicos (**art. 9º, § 1º**).

## Teste-se

**1.** Parar uma máquina à toa custa 500 reais. Não parar e quebrar custa 24.500. A partir de que chance vale parar?

**2.** O mesmo detector do paradoxo é usado em uma frota em que 50% das máquinas têm defeito. O alarme passa a ser confiável?

**3.** Um modelo distingue fotos de peças boas e ruins com 100% de acerto. As ruins foram todas fotografadas à noite. O que ele pode ter aprendido?

<details>
<summary><b>Ver respostas</b></summary>

**1.** $`500 / (500 + 24\,500) = 2\%`$.

**2.** Sim. Em 1 000 máquinas, há 475 alarmes verdadeiros e 25 falsos: 95%. O detector é o mesmo, e o contexto mudou.

**3.** A distinguir dia e noite. É uma forma de vazamento, e só uma prova com fotos em outras condições a revelaria.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 19.1 | O martelinho dentro do rolamento | nada |
| 19.2 | Um palpite com probabilidade | nada |
| 19.3 | A prova com cola | nada |
| 19.4 | O sensor que mente devagar | nada |
| 19.5 | Uma rede neural de oito neurônios | nada |
| 19.6 | Quantos dias ainda restam? | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 18](../capitulo_18-ver-e-agarrar/README.md) · [Sumário](../README.md) · [Capítulo 20 →](../capitulo_20-conversar-com-a-maquina/README.md)
