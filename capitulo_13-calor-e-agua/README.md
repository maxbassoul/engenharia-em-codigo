[← Capítulo 12](../capitulo_12-dividir-para-sustentar/README.md) · [Sumário](../README.md) · [Capítulo 14 →](../capitulo_14-corrente-e-sinal/README.md)

# Capítulo 13. O calor e a água

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_13-calor-e-agua/capitulo_13.ipynb) &nbsp; [Ver o notebook](./capitulo_13.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Por que uma chaleira esfria, um cano estala e uma geladeira gasta mais no verão, se são coisas tão diferentes?

![À esquerda, acrescentar 5 centímetros de isolante a uma parede reduz o calor de 520 para 110 watts. À direita, o cruzamento da curva da bomba com a do tubo define a vazão](./imagens/aula.png)

## Uma história para começar

Toque, na mesma sala, uma maçaneta de metal e uma porta de madeira. O metal parece mais frio. Um termômetro mostraria que as duas estão à mesma temperatura. O que a sua mão sente não é a temperatura, e sim o **ritmo com que o calor sai dela**. O metal leva o calor embora depressa.

Calor, água e corrente elétrica têm algo em comum: algo **flui** porque existe um **desnível**, e um **obstáculo** controla o ritmo. Quem entende essa frase entende metade da engenharia térmica e hidráulica.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Temperatura** | Grau de agitação das partículas |
| **Calor** | Energia em trânsito, do quente para o frio, em joules |
| **Calor específico ($`c`$)** | Energia para aquecer 1 kg em 1 grau |
| **Calor latente** | Energia para mudar de estado sem mudar a temperatura |
| **Potência** | Energia por segundo, em watts |
| **Resistência térmica** | Dificuldade que um material impõe à passagem do calor |
| **Vazão** | Volume que passa por segundo |
| **Perda de carga** | Pressão, ou altura, gasta para vencer o atrito |
| **Rendimento** | O que se aproveita dividido pelo que se gastou |

## As ideias por trás das fórmulas

### 1. Aquecer custa energia, e a água cobra caro

A energia para aquecer sai da **equação do calor sensível**:

```math
Q = m\,c\,\Delta T
```

Massa, vezes a "teimosia" do material, vezes a mudança de temperatura. Para ferver, a temperatura não muda, e vale a **equação do calor latente**, $`Q = m\,L`$, em que $`L`$ é a energia para transformar 1 kg de líquido em vapor. Por que o chuveiro elétrico é tão potente? Ele aquece uns 6 litros por minuto, ou 0,1 kg por segundo. Para subir 15 °C:

```math
0{,}1 \times 4186 \times 15 \approx 6\,300\ \text{W}
```

O chuveiro só tem alguns segundos para fazer o serviço. Daí a potência. A teimosia da água também explica por que cidades litorâneas têm clima mais ameno: o mar demora a esquentar e a esfriar.

### 2. Paredes são resistores

Calor atravessando camadas segue a mesma lógica da corrente atravessando resistores. O desnível é a diferença de temperatura, e as resistências **se somam**. É a **lei de Fourier da condução de calor**:

```math
\text{calor por segundo} = \frac{\text{área} \times \Delta T}{R_1 + R_2 + R_3 + \dots}, \qquad R = \frac{\text{espessura}}{\text{condutividade}}
```

Uma parede de 20 m², com 15 cm de tijolo e 10 °C de diferença, deixa passar cerca de 520 W. Com 5 cm de isolante, 110 W. O isolante, três vezes mais fino, vale quase sete vezes o tijolo. É a **maior resistência** que manda, e por isso não adianta engrossar o que já é fraco.

### 3. Nenhuma máquina térmica aproveita tudo

Um motor recebe calor de uma fonte quente, transforma parte em trabalho e entrega o resto a uma fonte fria. O resto é obrigatório. Sadi Carnot encontrou, em 1824, o teto, o **rendimento máximo de Carnot**, hoje ligado à segunda lei da termodinâmica:

```math
\eta_{\max} = 1 - \frac{T_{\text{fria}}}{T_{\text{quente}}} \quad (\text{em kelvin})
```

Entre 600 K e 300 K, no máximo 50%. Nenhum projeto supera isso, e os reais ficam abaixo. Promessa de rendimento maior que o de Carnot é erro ou fraude.

![De 100 partes de calor que saem da fonte a 600 kelvin, 50 viram movimento e 50 vão para o ambiente a 300 kelvin](./imagens/caminho-do-calor.png)

O desenho mostra o motor perfeito entre 600 K e 300 K. A largura de cada faixa é a quantidade de energia.

### 4. Contracorrente: conversar com quem está no mesmo nível

Imagine duas filas trocando calor. Se andam no mesmo sentido, a diferença de temperatura começa enorme e logo se esgota, com as duas no meio-termo. Em sentidos opostos, cada trecho encontra um parceiro um pouco mais frio, e a troca continua até o fim. Pinguins e patos fazem isso nas pernas: o sangue que desce aquece o que sobe, e pouco calor se perde no gelo.

### 5. A bomba propõe, o tubo dispõe

A bomba oferece menos altura conforme a vazão cresce, e essa oferta é a **curva característica da bomba**. O tubo exige mais, por causa do atrito, e essa exigência é a **curva do sistema**. As duas se cruzam no **ponto de operação**, e **é ali que o sistema trabalha**. Trocar a bomba sem olhar o tubo costuma decepcionar. Um dado útil: quando o atrito domina, a potência varia aproximadamente com o cubo da rotação. Reduzir a velocidade para 80% derruba a potência para $`0{,}8^3 \approx 51\%`$. É daí que vem a economia dos inversores de frequência.

### 6. O trem de água

Água em movimento em um tubo longo é um trem. Fechar a válvula de repente é frear a locomotiva: os vagões de trás se comprimem, um após o outro, e uma onda de pressão percorre a linha. É o **golpe de aríete**, e a **equação de Joukowsky** dá o seu tamanho:

```math
\Delta p = \rho\,a\,\Delta v
```

Com $`a = 1200`$ m/s (a velocidade da onda) e a água a 1 m/s, a sobrepressão é de 12 bar, o equivalente a uma coluna de 120 metros de água. Fechar devagar dá tempo para a onda ir, voltar e aliviar. Quando a onda volta como alívio, a pressão pode cair tanto que a água forma bolhas de vapor, que depois implodem: é a **cavitação**.

## Por que tudo parte de um balanço

Energia não se cria nem se destrói, e a massa de água também não. Por isso, em qualquer pedaço do sistema, o que entra menos o que sai é igual ao que se acumula. É a mesma frase do capítulo 1. Dominar esse balanço dispensa decorar dezenas de fórmulas, porque quase todas são casos particulares dele.

## Onde isso se usa na prática

- **Edificações:** conforto térmico e economia de ar-condicionado.
- **Alimentos e vacinas:** cadeia do frio, das câmaras ao transporte.
- **Saneamento:** adutoras, estações elevatórias e proteção contra golpe de aríete.
- **Indústria química:** trocadores que reaproveitam o calor de um processo em outro.
- **Eletrônica:** dissipadores que impedem processadores de superaquecer.

## Erros comuns de quem começa

1. **Confundir calor com temperatura.** Uma faísca é muito quente e carrega pouco calor. Uma banheira morna, o contrário.
2. **Usar graus Celsius em razões.** O rendimento de Carnot exige kelvin.
3. **Escolher bomba pela vazão do catálogo.** O valor só vale para uma altura específica.
4. **Ignorar o que acontece no transitório.** Muitos tubos rompem ao parar, e não ao funcionar.

## Importância na engenharia e nas DCNs

Água e energia são recursos caros e disputados. Projetar bem um isolamento ou uma tubulação economiza por décadas.

**Fenômenos de Transporte**, **Física** e **Ciências do Ambiente** são conteúdos básicos (**art. 9º, § 1º**). O **art. 3º**, sobre o perfil do egresso, pede atenção aos aspectos ambientais e ao desenvolvimento sustentável, e a eficiência energética é o caminho mais direto até lá. No **art. 4º**, sobressaem o **inciso II**, de modelar fenômenos físicos, o **inciso III**, de definir parâmetros operacionais, e o **inciso IV**, de avaliar impactos econômicos e ambientais.

## Teste-se

**1.** Quanta energia é necessária para aquecer 2 kg de água de 20 a 70 °C?

**2.** Uma parede tem resistência 0,4 e recebe um isolante de resistência 1,2 na mesma unidade. Por quanto se divide o calor que passa?

**3.** Um vendedor oferece um motor que recebe calor a 400 K, descarta a 300 K e tem rendimento de 35%. Você compra?

<details>
<summary><b>Ver respostas</b></summary>

**1.** $`2 \times 4186 \times 50 \approx 419\,000`$ J, ou cerca de 0,12 kWh.

**2.** A resistência vai de 0,4 a 1,6, 4 vezes maior. O calor cai para um quarto.

**3.** Não. O limite de Carnot é $`1 - 300/400 = 25\%`$.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 13.1 | Ferver e secar | nada |
| 13.2 | O motor desenhado como um laço | nada |
| 13.3 | A parede da câmara fria | nada |
| 13.4 | Dois jeitos de aproveitar calor | nada |
| 13.5 | Onde a bomba decide trabalhar | nada |
| 13.6 | O tranco no cano | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 12](../capitulo_12-dividir-para-sustentar/README.md) · [Sumário](../README.md) · [Capítulo 14 →](../capitulo_14-corrente-e-sinal/README.md)
