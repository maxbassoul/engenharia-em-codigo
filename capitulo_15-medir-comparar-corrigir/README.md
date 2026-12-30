[← Capítulo 14](../capitulo_14-corrente-e-sinal/README.md) · [Sumário](../README.md) · [Capítulo 16 →](../capitulo_16-fabrica-que-conversa/README.md)

# Capítulo 15. Medir, comparar, corrigir

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_15-medir-comparar-corrigir/capitulo_15.ipynb) &nbsp; [Ver o notebook](./capitulo_15.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Por que tentar corrigir um erro com muita pressa quase sempre piora a situação?

![À esquerda, a malha fechada: alvo, controlador, processo e sensor ligados em círculo. À direita, três ajustes: um deixa erro, outro acerta o alvo e o terceiro balança sem parar](./imagens/aula.png)

## Uma história para começar

Feche os olhos e tente encostar a ponta do dedo no nariz. Agora repita com os olhos abertos, movendo o dedo até um ponto da tela. No segundo caso, você olha, compara, corrige e olha de novo, dezenas de vezes por segundo, sem pensar. O nome disso é **realimentação**.

No fim do século XVIII, James Watt adaptou às máquinas a vapor um dispositivo de esferas giratórias: se a máquina acelerava, as esferas subiam e fechavam o vapor. A máquina passou a cuidar de si mesma. O piloto automático, o freio ABS e o controle da sua temperatura corporal seguem o mesmo princípio.

## Conceitos e definições

| Termo | O que quer dizer | No carro com piloto automático |
|:--|:--|:--|
| **Referência** | O valor desejado | 100 km/h |
| **Medida** | O valor atual, informado pelo sensor | O velocímetro |
| **Erro** | Referência menos medida | "Faltam 4 km/h" |
| **Controlador** | Quem decide a ação | O computador de bordo |
| **Atuador** | Quem executa | O acelerador |
| **Perturbação** | O que atrapalha sem pedir licença | A subida |
| **Malha aberta** | Agir sem conferir | Pé fixo no acelerador |
| **Malha fechada** | Agir, medir e corrigir | Pé que se ajusta |
| **Atraso** | Tempo entre a ação e o efeito percebido | O motor demora a responder |

## As ideias por trás das fórmulas

### 1. Reagir ao presente: a parte proporcional

A regra mais natural é que a correção seja proporcional ao erro. É a **lei de controle proporcional**:

```math
\text{ação} = K_p \times \text{erro}
```

Há um problema escondido. Um aquário precisa ficar em 26 °C, em uma sala a 20 °C. Para compensar o calor perdido, o aquecedor tem de permanecer ligado. Mas, se o erro fosse zero, a ação seria zero e o aquário esfriaria. Então o sistema estaciona **antes** do alvo, com um erro que mantém o aquecedor trabalhando, o **erro em regime permanente** (em inglês, *offset*):

```math
\text{erro que sobra} = \frac{\text{diferença total}}{1 + \text{ganho da malha}}
```

Com ganho de malha 5, sobra $`6/(1+5) = 1`$ °C. Com ganho 20, sobra 0,3 °C. Nunca zero.

### 2. Lembrar o passado: a parte integral

E se o controlador tivesse memória e fosse somando o erro ao longo do tempo? Enquanto restar qualquer diferença, a soma cresce e a ação aumenta. Só há repouso com erro **exatamente zero**. É como a pessoa que ajusta o registro mais um pouquinho a cada minuto, enquanto não estiver bom.

O risco: se o aquecedor já está no máximo, a soma continua crescendo inutilmente. Quando o alvo é alcançado, há um acúmulo enorme a descontar, e a temperatura passa muito do ponto. A solução é parar de somar quando o atuador satura, o chamado *anti-windup*.

### 3. Antecipar o futuro: a parte derivativa

Se o erro está caindo rápido, é hora de aliviar antes de chegar, como quem freia ao se aproximar do semáforo. A derivada mede essa rapidez. Ela é útil e nervosa: amplifica o ruído do sensor, e por isso costuma vir acompanhada de um filtro. Também dá um tranco quando alguém muda o alvo de repente, o **pico derivativo**. Para evitá-lo, os controladores derivam a medida, e não o erro.

Juntas, as três formam o **PID**:

```math
u = \underbrace{K_p\,e}_{\text{presente}} + \underbrace{K_i \int e\,dt}_{\text{passado}} + \underbrace{K_d\,\frac{de}{dt}}_{\text{futuro}}
```

### 4. O inimigo é o atraso

No chuveiro com encanamento longo, você gira, não sente nada, gira mais, e então vem a água fervendo. A água errada já estava no caminho. Quanto maior o atraso em relação ao tempo de resposta do processo, **mais paciente** o controlador precisa ser. Essa única frase resume boa parte das receitas de sintonia, como as **regras SIMC**, usadas no notebook.

### 5. Controlar o que quer cair, e planejar adiante

Alguns sistemas são instáveis: uma vassoura na palma da mão cai se nada for feito. Mantê-la em pé exige olhar várias grandezas ao mesmo tempo (posição, velocidade, inclinação e giro) e dar um peso a cada uma, o que se chama **realimentação de estados**. Já o **controle preditivo** age como um enxadrista: simula as próximas horas, escolhe a melhor sequência, faz só o primeiro lance e replaneja quando chega informação nova.

## Por que a realimentação é tão poderosa

Porque ela dispensa conhecer tudo. O piloto automático não sabe a inclinação da estrada nem o peso das malas. Ele só vê que a velocidade caiu e corrige. A realimentação troca **conhecimento completo** por **observação constante**. O preço é que ela pode criar instabilidade onde não havia, quando reage forte demais a uma informação velha.

## Onde isso se usa na prática

- **Indústria:** temperatura, pressão, nível e vazão em praticamente toda planta.
- **Saúde:** bombas de insulina que ajustam a dose pela glicose medida.
- **Mobilidade:** drones, elevadores, freios ABS e controle de estabilidade.
- **Saneamento e energia:** bombear água fora do horário caro.
- **Fora da engenharia:** a taxa de juros é ajustada em resposta à inflação medida, com meses de atraso.

## Erros comuns de quem começa

1. **Aumentar o ganho até "ficar esperto".** Pouco depois do esperto vem o instável.
2. **Ajustar em cima do ruído.** Primeiro cuide da medida, depois do controle.
3. **Esquecer que o atuador tem limite.** Uma válvula não abre 140%.
4. **Sintonizar só para seguir o alvo.** Teste também com perturbações, como a porta do forno aberta.

## Importância na engenharia e nas DCNs

Controle é o que transforma uma máquina em um sistema que se sustenta. Está em todas as habilitações, da agrícola à biomédica.

O **art. 4º, inciso IV**, menciona expressamente **implantar, supervisionar e controlar** soluções de engenharia. O **inciso II** comparece na identificação do processo por ensaio, e o **inciso III**, na definição de parâmetros operacionais. A economia de energia obtida com planejamento atende aos aspectos econômicos e ambientais do **art. 3º**. Matemática, Física, Eletricidade e Algoritmos e Programação formam a base (**art. 9º, § 1º**).

## Teste-se

**1.** Uma torradeira que funciona só por tempo usa malha aberta ou fechada?

**2.** Um controle proporcional deixa sobrar 2 °C de erro. Aumentar muito o ganho resolve? Que outra saída existe?

**3.** Em qual situação você ajustaria um controlador com mais calma: forno com resposta em 60 s e atraso de 2 s, ou forno com resposta em 60 s e atraso de 30 s?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Aberta. Ela não mede a cor da torrada, e por isso o segundo lote, com a torradeira já quente, sai mais escuro.

**2.** Reduz o erro, sem eliminá-lo, e pode causar oscilação. A saída é acrescentar a parte integral.

**3.** No segundo, com atraso de 30 s. A informação chega velha, e reagir com força provoca oscilação.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 15.1 | A pressa no chuveiro | nada |
| 15.2 | O forno que quase chega | nada |
| 15.3 | Um controlador de verdade | nada |
| 15.4 | Perguntar ao forno antes de ajustar | nada |
| 15.5 | Equilibrar uma vassoura | nada |
| 15.6 | Planejar, dar um passo, planejar de novo | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 14](../capitulo_14-corrente-e-sinal/README.md) · [Sumário](../README.md) · [Capítulo 16 →](../capitulo_16-fabrica-que-conversa/README.md)
