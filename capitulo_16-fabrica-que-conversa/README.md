[← Capítulo 15](../capitulo_15-medir-comparar-corrigir/README.md) · [Sumário](../README.md) · [Capítulo 17 →](../capitulo_17-dar-forma/README.md)

# Capítulo 16. A fábrica que conversa

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_16-fabrica-que-conversa/capitulo_16.ipynb) &nbsp; [Ver o notebook](./capitulo_16.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como máquinas de fabricantes e épocas diferentes trabalham juntas sem se atropelar?

![À esquerda, o ciclo do controlador: ler entradas, decidir, escrever saídas e comunicar. À direita, o tempo planejado diminui com paradas, lentidão e refugo até 84,6%](./imagens/aula.png)

## Uma história para começar

No fim dos anos 1960, mudar o modelo do carro em uma linha de montagem significava refazer a fiação de armários repletos de relés. A General Motors pediu uma alternativa, e dela nasceu o **controlador lógico programável**, o CLP. A lógica, que antes estava nos fios, passou para a memória. Mudar a fábrica virou mudar um programa.

Meio século depois, a questão é outra: não basta que cada máquina funcione, elas precisam **conversar**. Entre si, com os sistemas de gestão e, principalmente, com as pessoas.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **CLP** | Computador robusto que comanda máquinas em ciclos repetidos |
| **Varredura** | Uma volta completa do ciclo: ler, decidir, escrever |
| **Máquina de estados** | Descrição de um processo por situações e pelas condições que levam de uma a outra |
| **Protocolo** | Regras combinadas para trocar mensagens |
| **Verificação de integridade** | Bytes extras que denunciam se a mensagem foi corrompida |
| **Publicar e assinar** | Quem mede avisa um intermediário, que repassa a quem pediu |
| **IHM** | Interface homem-máquina: a tela do operador |
| **OEE** | Índice que junta disponibilidade, ritmo e qualidade |

## As ideias por trás das fórmulas

### 1. O mundo em fotografias

O CLP não enxerga continuamente. Ele fotografa as entradas, decide com base na foto e age. Se um evento dura menos que o intervalo entre fotos, pode passar despercebido. É a **probabilidade de detecção do pulso**:

```math
P(\text{perceber}) = \frac{\text{duração do evento}}{\text{tempo de varredura}}
```

Vale quando o evento é mais curto que a varredura. Se for mais longo, é percebido sempre. Um pulso de 3 ms em um ciclo de 12 ms é visto só em 25% das vezes. Para eventos rápidos há entradas especiais, que guardam a ocorrência até a próxima leitura. A ideia é a mesma da amostragem do capítulo 5.

### 2. Estar em um lugar de cada vez

Uma catraca de metrô está **bloqueada** ou **liberada**. O bilhete válido a leva de um estado ao outro, e a passagem da pessoa a traz de volta. Desenhar estados e transições evita o emaranhado de condições que ninguém entende seis meses depois. Também força a pergunta mais útil do projeto: **o que acontece se o esperado não acontecer?** Daí surgem o estado de falha e o tempo-limite, contado por um **cão de guarda** (em inglês, *watchdog*), que avisa quando um passo demora demais.

### 3. O telefone sem fio com conferência

Em um ambiente cheio de motores, um bit pode inverter no caminho. A defesa mais simples é a **paridade**: acrescente um bit para que o total de uns seja sempre par. Se chegar ímpar, houve erro. Dois erros, porém, se compensam. O CRC, usado no Modbus, trata a mensagem como um número enorme e envia o resto de uma divisão. Nela, a subtração é trocada pelo **XOR**, o "ou exclusivo": bits iguais dão 0, e diferentes dão 1. Com 16 bits, a chance de um defeito aleatório qualquer passar é de aproximadamente

```math
\frac{1}{2^{16}} = \frac{1}{65\,536}
```

Atenção a uma diferença essencial: o CRC detecta **acidentes**, não **ataques**. Quem altera a mensagem de propósito recalcula o CRC. Contra má-fé, use os lacres do capítulo 8.

### 4. Falar só quando há novidade

Um sensor que transmite a cada segundo repete a mesma coisa quase o dia todo. Com a **banda morta**, ele só avisa se o valor mudou mais que certo limite. A rede alivia, e o preço é um erro máximo igual à banda. Acrescenta-se um aviso periódico de "estou vivo" (em inglês, *heartbeat*, batimento do coração), porque o silêncio pode significar tanto "nada mudou" quanto "eu quebrei".

### 5. Três perdas que se multiplicam

OEE vem do inglês *overall equipment effectiveness*, a eficácia global do equipamento:

```math
OEE = \text{disponibilidade} \times \text{desempenho} \times \text{qualidade}
```

Uma máquina com 90%, 95% e 99% parece ótima em cada item e entrega **84,6%**. Com três notas de 90%, o resultado é 72,9%. A multiplicação está correta porque as perdas agem em sequência: só se produz no tempo em que a máquina roda, e só se aproveita o que saiu bom. O valor do índice não está no número final, e sim em mostrar **qual das três** atacar.

## Por que a tela do operador é assunto de engenharia

Um alarme que toca a toda hora ensina as pessoas a ignorá-lo. Depois, no dia em que importa, ninguém olha. A **histerese** do capítulo 3 reaparece aqui: o alarme dispara em um limite e só rearma, isto é, fica pronto para tocar de novo, bem abaixo dele. Boas telas são discretas quando tudo vai bem e reservam a cor forte para o que exige ação. Considerar a atenção humana como recurso limitado é projeto, e não enfeite.

## Onde isso se usa na prática

- **Bebidas e alimentos:** enchimento, tampagem e rotulagem.
- **Prédios inteligentes:** elevadores, iluminação e climatização.
- **Agricultura:** irrigação acionada pela umidade do solo.
- **Saneamento:** estações remotas supervisionadas a distância.
- **Cidades:** semáforos coordenados e medição inteligente de energia.

## Erros comuns de quem começa

1. **Testar só com eventos lentos.** O defeito aparece no pulso curto.
2. **Não prever perda de comunicação.** Defina o que a máquina faz quando fica sozinha.
3. **Ligar equipamentos à internet sem proteção.** Muitos protocolos industriais nasceram sem senha.
4. **Usar software comum como única segurança de pessoas.** Proteções de máquinas seguem a NR-12 e usam dispositivos próprios.

## Importância na engenharia e nas DCNs

A automação integra mecânica, elétrica, computação e gestão. Quase ninguém a faz sozinho.

O **art. 4º, inciso IV**, pede que se saiba implantar, supervisionar e controlar soluções, gerindo pessoas, materiais e **informação**. O **inciso VI** valoriza equipes multidisciplinares, e o **inciso I** lembra que o usuário, aqui o operador, está no centro do projeto. O **Desenho Universal**, incluído entre os conteúdos básicos pela Resolução CNE/CES nº 1/2021, orienta interfaces que todos consigam usar, inclusive quem não distingue certas cores. Completam a base Algoritmos e Programação, Informática, Eletricidade e Administração e Economia (**art. 9º, § 1º**).

## Teste-se

**1.** Uma máquina tem disponibilidade de 80%, desempenho de 100% e qualidade de 95%. Qual é o OEE e onde agir primeiro?

**2.** Desenhe os estados de um micro-ondas. Que transição garante a segurança?

**3.** Um sensor com banda morta de 0,5 °C está em silêncio há uma hora. O que você pode concluir?

<details>
<summary><b>Ver respostas</b></summary>

**1.** $`0{,}80 \times 1 \times 0{,}95 = 76\%`$. Primeiro, as paradas: é a maior perda.

**2.** Parado, aquecendo e pausado, por exemplo. A transição essencial: abrir a porta leva de "aquecendo" para "pausado" imediatamente, em qualquer instante.

**3.** Sem aviso periódico, quase nada: ou a temperatura variou menos que 0,5 °C, ou o sensor parou. Com aviso periódico recebido, a primeira hipótese.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 16.1 | O botão apertado depressa demais | nada |
| 16.2 | A máquina que sabe em que passo está | nada |
| 16.3 | Ler um medidor, byte a byte | nada |
| 16.4 | Um mural de recados para sensores | nada |
| 16.5 | Para onde foram as horas do turno | nada |
| 16.6 | A tela do operador | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 15](../capitulo_15-medir-comparar-corrigir/README.md) · [Sumário](../README.md) · [Capítulo 17 →](../capitulo_17-dar-forma/README.md)
