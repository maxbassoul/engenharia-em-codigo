[← Capítulo 13](../capitulo_13-calor-e-agua/README.md) · [Sumário](../README.md) · [Capítulo 15 →](../capitulo_15-medir-comparar-corrigir/README.md)

# Capítulo 14. A corrente e o sinal

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_14-corrente-e-sinal/capitulo_14.ipynb) &nbsp; [Ver o notebook](./capitulo_14.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como a mesma eletricidade consegue fazer duas coisas tão diferentes: mover uma máquina e carregar uma mensagem?

![À esquerda, a carga do capacitor chega a 63% em uma constante de tempo e a 95% em três. À direita, o triângulo de potências mostra o efeito do capacitor na correção](./imagens/aula.png)

## Uma história para começar

Compare um rio com um telégrafo de tambores. No rio, interessa a **quantidade** de água que move a roda do moinho. No tambor, a energia do som é mínima, e o que interessa é o **padrão** das batidas. A eletricidade faz os dois papéis. Nos cabos de uma fábrica ela é o rio. No fio do microfone ela é o tambor.

Este capítulo percorre as duas margens: a **corrente**, que entrega energia, e o **sinal**, que transporta informação. As leis são as mesmas. O que muda é a pergunta.

## Conceitos e definições

| Termo | O que quer dizer | Comparação com água |
|:--|:--|:--|
| **Tensão ($`V`$)** | Diferença de energia por carga | Desnível entre dois reservatórios |
| **Corrente ($`I`$)** | Carga que passa por segundo | Vazão |
| **Resistência ($`R`$)** | Oposição à passagem | Cano estreito |
| **Capacitor ($`C`$)** | Guarda carga | Balde |
| **Indutor ($`L`$)** | Resiste a mudanças na corrente | Roda pesada dentro do cano |
| **Corrente alternada** | A que vai e volta, 60 vezes por segundo no Brasil | Maré muito rápida |
| **Fator de potência** | Fração da corrente que realmente trabalha | Copo de chope: líquido em relação ao total |
| **Filtro** | Circuito que deixa passar umas frequências e segura outras | Peneira |

## As ideias por trás das fórmulas

### 1. Nada se perde no caminho

Em um cruzamento, os carros que chegam são os que saem. Gustav Kirchhoff disse o mesmo das cargas, em 1845. É a **lei dos nós**, ou primeira lei de Kirchhoff:

```math
\text{correntes que entram no nó} = \text{correntes que saem}
```

Escreva essa frase para cada junção, use a lei de Ohm ($`V = R\,I`$) em cada ligação, e o circuito inteiro vira um sistema de equações, a **análise nodal**. É a mesma estrutura do capítulo 12: tensões no lugar de deslocamentos, correntes no lugar de forças. Quem aprendeu uma, ganhou a outra.

### 2. Encher um balde que resiste

Quanto mais cheio o capacitor, menor o desnível que empurra a carga e mais lenta a entrada. O ritmo depende do produto de $`R`$ por $`C`$, a **constante de tempo**:

```math
\tau = R\,C
```

Com 10 000 ohms e 100 microfarads, $`\tau = 1`$ s. Depois de um $`\tau`$, a carga chega a 63%. Depois de três, a 95%. Depois de cinco, a 99%. **Esses números valem para qualquer capacitor**, e reaparecem em remédios no sangue, cafés esfriando e sensores respondendo.

### 3. A corrente que passeia

Motores precisam criar um campo magnético, que se forma e se desfaz a cada ciclo. A energia desse campo vai e volta, sem trabalhar, mas ocupa os cabos. Três potências descrevem a situação e formam um triângulo retângulo, o **triângulo das potências**:

```math
(\text{aparente})^2 = (\text{ativa})^2 + (\text{reativa})^2
```

Uma carga de 10 kW com fator de potência 0,8 exige 12,5 kVA da rede e movimenta 7,5 kvar de reativo. Um capacitor de 4,2 kvar ao lado do motor fornece parte desse vaivém, leva o fator a 0,95 e reduz a corrente da rede em quase 16%. No Brasil, o fator de referência é 0,92, e as unidades que ficam abaixo pagam por isso.

### 4. A peneira de frequências

Um capacitor em uma linha de sinal funciona como a inércia de uma porta pesada: movimentos lentos passam, tremores rápidos não. A fronteira é a **frequência de corte**:

```math
f_c = \frac{1}{2\pi\,R\,C}
```

Com 10 000 ohms e 1,6 nanofarad, o corte fica perto de 10 000 Hz. Para comparar grandezas muito diferentes, usa-se o **decibel**, uma escala que conta multiplicações: cada divisão da amplitude por 10 subtrai 20 dB. São 20, e não 10, porque a potência cresce com o quadrado da tensão. O ouvido humano também percebe por multiplicações.

### 5. Alisar a tomada

Um carregador dobra a parte negativa da onda para cima com quatro diodos, a **ponte retificadora**, e usa um capacitor para preencher os vales. Quanto sobra de **ondulação** (em inglês, *ripple*)?

```math
\Delta V \approx \frac{I}{2\,f\,C}
```

É a lógica da caixa-d'água: o nível cai mais se o consumo ($`I`$) for grande e menos se os enchimentos ($`2f`$ por segundo) forem frequentes ou a caixa ($`C`$) for grande. Com 0,5 A, 60 Hz e 1 000 µF, a ondulação é de cerca de 4,2 V. A fórmula exagera um pouco, porque supõe descarga durante o ciclo inteiro, e errar para o lado seguro é aceitável em um primeiro cálculo.

## Por que limpar um sinal sempre custa alguma coisa

Para saber se um salto é ruído ou notícia, o filtro precisa **esperar** para ver o que vem depois. Mais limpeza significa mais atraso. Em uma gravação, o atraso pode ser anulado filtrando de trás para frente, porque o futuro já é conhecido. Em um freio ABS, não há futuro gravado. Reconhecer se o problema é ao vivo ou não é a primeira decisão do projeto.

## Onde isso se usa na prática

- **Instalações prediais e industriais:** dimensionamento de cabos e bancos de capacitores.
- **Áudio:** equalizadores e caixas de som que separam graves e agudos.
- **Medicina:** eletrocardiogramas sem a interferência da rede elétrica.
- **Carregadores e fontes:** de celulares a carros elétricos.
- **Energias renováveis:** conexão de painéis solares à rede.

## Erros comuns de quem começa

1. **Dizer que a corrente "se gasta".** Ela é a mesma na ida e na volta. O que se transfere é energia.
2. **Somar potências ativa e reativa diretamente.** Elas se combinam como catetos.
3. **Filtrar sem avisar.** Um sinal filtrado precisa informar qual filtro foi usado.
4. **Mexer em circuito energizado.** Simular é seguro. Instalações reais seguem a NR-10 e exigem profissional habilitado.

## Importância na engenharia e nas DCNs

Todas as engenharias dependem de eletricidade, para acionar ou para medir. Quem não projeta circuitos ainda precisa conversar com quem projeta.

**Eletricidade** é conteúdo básico para todas as habilitações (**art. 9º, § 1º**), com Física e Matemática. O **art. 4º, inciso II**, aparece na modelagem dos circuitos, e o **inciso III**, na escolha de componentes. A segurança do trabalho, lembrada no **art. 3º** entre os aspectos que o egresso deve considerar, e o respeito às normas, no **inciso VII** do art. 4º, têm aqui um campo evidente de aplicação.

## Teste-se

**1.** Um sensor tem constante de tempo de 2 s. Quanto esperar para que ele mostre 95% de uma mudança?

**2.** Um sinal foi atenuado em 40 dB. Que fração da amplitude restou?

**3.** Uma carga consome 6 kW e 8 kvar. Qual é a potência aparente? E o fator de potência?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Três constantes de tempo: 6 s.

**2.** 40 dB são duas divisões por 10: resta 1/100.

**3.** $`\sqrt{6^2 + 8^2} = 10`$ kVA. Fator de potência: 6/10 = 0,6.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 14.1 | A matriz que resolve circuitos | nada |
| 14.2 | Encher e esvaziar um capacitor | nada |
| 14.3 | A corrente que não trabalha | nada |
| 14.4 | Uma peneira para frequências | nada |
| 14.5 | Limpar sem atrasar | nada |
| 14.6 | Da tomada à bateria | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 13](../capitulo_13-calor-e-agua/README.md) · [Sumário](../README.md) · [Capítulo 15 →](../capitulo_15-medir-comparar-corrigir/README.md)
