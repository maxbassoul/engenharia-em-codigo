[← Capítulo 8](../capitulo_08-codigo-confiavel/README.md) · [Sumário](../README.md) · [Capítulo 10 →](../capitulo_10-o-melhor-possivel/README.md)

# Capítulo 9. Raízes, integrais e o futuro

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_09-raizes-integrais-e-futuro/capitulo_09.ipynb) &nbsp; [Ver o notebook](./capitulo_09.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** O que fazer quando a equação existe, a resposta existe e nenhuma fórmula consegue chegar até ela?

![À esquerda, o método de Newton parte do palpite 5 e escorrega pela tangente até a raiz de 10. À direita, dobrar o número de passos divide o erro de Euler por 2 e o de Runge-Kutta por 16](./imagens/aula.png)

## Uma história para começar

Estacionar um carro é um método numérico. Ninguém calcula a trajetória exata: você esterça, anda um pouco, olha, corrige e repete até ficar **bom o bastante**. O resultado não é perfeito, e a distância até o meio-fio é aceitável para a finalidade.

A maior parte das equações que interessam à engenharia não tem solução em fórmula. Durante séculos, isso foi um beco. Com o computador, virou apenas uma mudança de atitude: em vez de "qual é a resposta exata?", perguntamos "**como me aproximo, e quanto falta?**".

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Raiz** | Valor que faz uma função dar zero |
| **Iteração** | Cada volta de um processo repetido |
| **Tolerância** | Erro que você aceita antes de parar |
| **Passo** | Tamanho do avanço a cada volta, geralmente $`h`$ |
| **Ordem do método** | Velocidade com que o erro cai quando o passo diminui |
| **Estabilidade** | Capacidade de não amplificar os próprios erros |
| **Equação diferencial** | Equação que informa o ritmo de mudança, e não o valor |

## As ideias por trás das fórmulas

### 1. Bisseção: lenta e teimosa

Se a função é contínua, negativa em um ponto e positiva em outro, ela cruza o zero no caminho. Olhe o meio, veja em qual metade está o cruzamento e descarte a outra. A cada volta a dúvida cai pela metade:

```math
\text{dúvida depois de } n \text{ voltas} = \frac{\text{dúvida inicial}}{2^{n}}
```

De 1 metro para 1 milímetro são 10 voltas, porque $`2^{10} = 1024`$. Ela não é rápida, mas não falha.

### 2. Newton: rápido e ousado

Em vez de cortar ao meio, o **método de Newton-Raphson** usa a **inclinação** da curva. No ponto atual, trace a tangente e escorregue por ela até o zero:

```math
x_{\text{novo}} = x - \frac{f(x)}{f'(x)}
```

A fração é "altura dividida pela inclinação", isto é, a distância horizontal até o chão. Para a raiz de 10, partindo de 3, a primeira volta dá 3,1667 e a segunda dá 3,1623, já com quatro casas corretas. Perto da raiz, o número de algarismos certos **dobra** a cada volta. Longe dela, o método pode disparar para o lado errado. Por isso as bibliotecas combinam os dois: a segurança da bisseção com a pressa de Newton.

### 3. Integrar é somar fatias

A área sob uma curva pode ser cortada em tiras. Se o topo de cada tira for uma reta, temos trapézios, e o método se chama **regra dos trapézios**. Para $`f(x) = x^2`$ entre 0 e 1, com 4 tiras, a soma é 0,34375. O valor exato é 0,33333. Erro de 3%, com quatro contas. Dobrar as tiras divide esse erro por 4.

Pense no terreno de um rio: mede-se a largura a cada dez metros e somam-se os trapézios. O topógrafo faz integrais sem usar o nome.

### 4. Prever o futuro, um passo de cada vez

Uma equação diferencial diz **para onde** o sistema vai a partir de onde está. Euler olha a direção no começo do passo e segue reto. Runge-Kutta de quarta ordem consulta a direção quatro vezes dentro do passo e tira uma média ponderada: os pesos são 1, 2, 2 e 1, porque os olhares do meio representam melhor o passo inteiro.

| Se eu cortar o passo pela metade | Trabalho | Erro |
|:--|:-:|:-:|
| Euler | 2 vezes | cai para 1/2 |
| Runge-Kutta (4ª ordem) | 2 vezes | cai para 1/16 |

É o que mostram as duas retas da figura, uma muito mais inclinada que a outra.

### 5. Quando a simulação enlouquece

Suponha algo que desaparece aos poucos, com tempo característico $`\tau`$. Euler multiplica o valor, a cada passo, por $`(1 - h/\tau)`$, o **fator de amplificação**. Se $`h`$ for maior que $`2\tau`$, esse fator passa de 1 em tamanho e o valor **cresce**, com sinal alternado, quando deveria sumir. Não é imprecisão: é um comportamento inventado pelo método. Sempre que uma simulação oscilar de modo estranho, reduza o passo antes de culpar a física.

## Por que aceitar uma resposta aproximada

Porque os dados de entrada já são aproximados. Se o comprimento de uma peça foi medido com erro de 1%, calcular o resultado com 12 casas é desperdício. O bom método entrega um erro **conhecido** e bem menor que o dos dados. Aproximação controlada é rigor. Aproximação sem estimativa de erro é palpite.

## Onde isso se usa na prática

- **Linhas de transmissão:** cálculo da flecha dos cabos entre torres.
- **Postos e indústrias:** conversão da altura do líquido em volume dentro de tanques deitados.
- **Indústria automotiva:** simulação de suspensões antes do protótipo.
- **Previsão do tempo:** integração de equações do ar em milhões de pontos.
- **Astronáutica:** cálculo de trajetórias, corrigidas durante a viagem.

## Erros comuns de quem começa

1. **Comparar com um único passo.** Rode com $`h`$ e com $`h/2`$. Se a resposta mudou muito, ainda não convergiu.
2. **Esquecer o limite de iterações.** Newton pode nunca chegar.
3. **Escolher o método mais sofisticado por vaidade.** Às vezes a bisseção resolve em dez linhas.
4. **Ignorar que há várias raízes.** O palpite inicial decide qual delas você encontra.

## Importância na engenharia e nas DCNs

Todo software de simulação que você usará na carreira é uma coleção desses métodos. Quem os conhece sabe quando desconfiar da tela colorida.

O **art. 4º, inciso II**, fala em **prever os resultados dos sistemas por meio dos modelos**, e a solução numérica de equações é o motor dessas previsões. O **inciso VIII**, de aprender com autonomia, também se aplica: ferramentas mudam, fundamentos ficam. Matemática, Algoritmos e Programação e Física são os conteúdos básicos envolvidos (**art. 9º, § 1º**).

## Teste-se

**1.** Quantas voltas de bisseção reduzem uma dúvida de 8 m para menos de 1 cm?

**2.** Uma simulação com Euler tem erro de 0,8 °C. Quantas vezes é preciso aumentar o número de passos para chegar perto de 0,1 °C?

**3.** Um sensor tem $`\tau = 0{,}5`$ s. Qual é o maior passo com que Euler não explode?

<details>
<summary><b>Ver respostas</b></summary>

**1.** É preciso $`2^n > 800`$. Como $`2^9 = 512`$ e $`2^{10} = 1024`$, são 10 voltas.

**2.** O erro de Euler é proporcional ao passo. Para dividi-lo por 8, são 8 vezes mais passos.

**3.** O limite é $`2\tau = 1`$ s. Para uma resposta que além de estável seja precisa, use algo bem menor, como 0,05 s.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 9.1 | A raiz de 2, de argila e de silício | nada |
| 9.2 | O cabo entre as torres | nada |
| 9.3 | Quanto combustível há no tanque deitado | nada |
| 9.4 | O café, em passos grandes e pequenos | nada |
| 9.5 | Dois amortecedores no quebra-molas | nada |
| 9.6 | Quando o passo explode | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 8](../capitulo_08-codigo-confiavel/README.md) · [Sumário](../README.md) · [Capítulo 10 →](../capitulo_10-o-melhor-possivel/README.md)
