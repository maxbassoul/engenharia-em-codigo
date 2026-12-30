[← Capítulo 3](../capitulo_03-decidir-repetir-nomear/README.md) · [Sumário](../README.md) · [Capítulo 5 →](../capitulo_05-vetores-e-graficos/README.md)

# Capítulo 4. Dados que contam histórias

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_04-dados-que-contam-historias/capitulo_04.ipynb) &nbsp; [Ver o notebook](./capitulo_04.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como ouvir o que os dados dizem sem ser enganado pelo que eles escondem?

![À esquerda, um único valor de 50 leva a média para 18, enquanto a mediana fica em 10. À direita, a corrente de 13,6 miliamperes corresponde a 6 bar](./imagens/aula.png)

## Uma história para começar

Na Segunda Guerra, militares estudaram os aviões que voltavam das missões e marcaram onde havia buracos de bala. A ideia era reforçar as áreas mais atingidas. O estatístico Abraham Wald sugeriu o contrário: reforçar onde **não** havia buracos. Os aviões atingidos nesses pontos não tinham voltado para ser contados.

O erro que ele evitou chama-se **viés de sobrevivência**. A primeira pergunta diante de uma tabela não é "qual é a média?". É "**o que ficou de fora?**".

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Dado** | Registro de uma observação: um valor, com unidade, momento e origem |
| **Série temporal** | Dados ordenados no tempo |
| **Média** | O valor que cada um teria se o total fosse dividido por igual |
| **Mediana** | O valor do meio, depois de colocar todos em ordem |
| **Valor extremo (*outlier*)** | Observação muito distante das demais. Pode ser erro ou descoberta |
| **Dado faltante** | Medida que deveria existir e não existe. Diferente de zero |
| **Viés de seleção** | Distorção causada pelo modo como os dados foram escolhidos |
| **Rastreabilidade** | Capacidade de dizer de onde veio cada número e o que foi feito com ele |

## As ideias por trás das fórmulas

### 1. Da corrente elétrica à grandeza física

Muitos instrumentos industriais enviam a medida como uma corrente entre 4 e 20 mA. Converter é aplicar uma **regra de três com ponto de partida**. Pergunte que fração do caminho entre 4 e 20 já foi percorrida e percorra a mesma fração na escala física:

```math
\text{fração} = \frac{I - 4}{20 - 4}, \qquad \text{medida} = \text{mínimo} + \text{fração} \times (\text{máximo} - \text{mínimo})
```

Um transmissor de 0 a 10 bar que envia 13,6 mA percorreu 9,6 dos 16 mA, ou 60%. A pressão é 6 bar.

E por que começar em 4, e não em zero? Porque assim o zero fica livre para significar **"o fio rompeu"**. Um bom sistema de medição distingue "nada" de "não sei".

### 2. Média e mediana respondem a perguntas diferentes

Considere as medidas 10, 11, 9, 10 e 50. A **média aritmética** é

```math
\bar{x} = \frac{10 + 11 + 9 + 10 + 50}{5} = 18
```

Nenhuma medida ficou perto de 18. A mediana, com os valores em ordem (9, 10, **10**, 11, 50), é 10. A média usa a distância de cada valor e por isso é arrastada pelo extremo. A mediana só usa a **posição**.

Não existe a melhor das duas. Para a conta de energia, o que importa é o total, e a média serve. Para dizer como é uma medida típica na presença de falhas, prefira a mediana.

### 3. Uma régua resistente para achar o estranho

Para decidir se 50 é estranho, é preciso saber quanto os dados costumam variar. Tome a distância de cada um até a mediana (0, 1, 1, 0, 40) e calcule a mediana dessas distâncias: 1. Esse é o **desvio absoluto mediano**. O valor 50 está a 40 desvios do centro, o que é muito suspeito. Usar mediana duas vezes evita que o próprio valor absurdo estrague a régua que deveria flagrá-lo.

### 4. Potência não é energia

Potência é o ritmo, como a velocidade do carro. Energia é o acumulado, como a distância percorrida.

```math
\text{energia} = \text{potência} \times \text{tempo}
```

Um aparelho de 2 kW ligado por 3 h consome 6 kWh. Quando a potência varia, soma-se pedacinho por pedacinho. A maior potência média em um intervalo, que no Brasil é de 15 minutos, é a **demanda**, cobrada à parte nas fábricas. Já o **fator de carga** (potência média dividida pela máxima) mede quanto a instalação é bem aproveitada: perto de 1, o uso é parelho. Perto de 0, paga-se por uma estrutura que passa o dia ociosa.

## Por que guardar o que foi descartado

Limpar dados é tomar decisões, e decisões precisam de registro. Se você apaga uma leitura e não anota, quem vier depois não saberá se havia um defeito no sensor ou um evento real. Uma regra prática: **nunca altere o dado bruto**. Trabalhe sobre uma cópia, marque o que foi recusado e diga por quê.

## Onde isso se usa na prática

- **Manutenção:** acompanhar temperatura e vibração de máquinas ao longo dos meses.
- **Gestão de energia:** descobrir a hora do pico e negociar o contrato de demanda.
- **Meio ambiente:** tratar séries de chuva e de qualidade do ar com falhas de estação.
- **Saúde:** separar um exame alterado de um erro de laboratório.
- **Engenharia de tráfego:** definir o volume típico de uma via por hora do dia.

## Erros comuns de quem começa

1. **Preencher lacunas com zero.** Um forno a 0 °C e um forno sem leitura são situações diferentes.
2. **Apagar todo valor estranho.** Às vezes ele é a notícia mais importante da tabela.
3. **Olhar só o resumo.** Desenhe os dados antes de calcular qualquer coisa.
4. **Ignorar quem não aparece.** Pergunte sempre como a amostra foi formada.

## Importância na engenharia e nas DCNs

A engenharia trabalha com evidências, e evidência mal colhida leva a decisões erradas com aparência de rigor.

As DCNs tratam disso no **art. 4º, inciso II**, ao pedir modelagem com ferramentas **estatísticas** e experimentos que gerem resultados reais, e no **inciso I**, que menciona técnicas de observação, registro e análise. Há ainda uma dimensão ética: esconder dados inconvenientes fere a responsabilidade profissional de que trata o **inciso VII**. Estatística, Informática e Metodologia Científica e Tecnológica são os conteúdos básicos centrais (**art. 9º, § 1º**).

## Teste-se

**1.** Um transmissor de temperatura vai de −50 a 150 °C e envia 12 mA. Qual é a temperatura?

**2.** Em uma empresa com nove salários de 3 mil reais e um de 63 mil, qual é a média? E a mediana? Qual descreve melhor o funcionário típico?

**3.** Um site mostra só avaliações de clientes que terminaram a compra. Que viés existe aí?

<details>
<summary><b>Ver respostas</b></summary>

**1.** 12 mA é metade do caminho entre 4 e 20. Metade da escala, partindo de −50, dá 50 °C.

**2.** Média: (27 + 63) / 10 = 9 mil reais. Mediana: 3 mil reais. A mediana descreve melhor o funcionário típico.

**3.** Viés de sobrevivência: quem desistiu no meio, talvez por causa dos problemas do site, não foi ouvido.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 4.1 | Os voos que faltavam no gráfico | nada |
| 4.2 | Um cadastro de sensores | nada |
| 4.3 | Gravar, reler e desconfiar | nada |
| 4.4 | Uma semana de consumo em uma tabela | nada |
| 4.5 | O dia típico da fábrica | Código 4.4 |
| 4.6 | Média, mediana e uma leitura absurda | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 3](../capitulo_03-decidir-repetir-nomear/README.md) · [Sumário](../README.md) · [Capítulo 5 →](../capitulo_05-vetores-e-graficos/README.md)
