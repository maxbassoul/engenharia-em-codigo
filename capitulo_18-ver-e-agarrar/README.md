[← Capítulo 17](../capitulo_17-dar-forma/README.md) · [Sumário](../README.md) · [Capítulo 19 →](../capitulo_19-aprender-com-a-planta/README.md)

# Capítulo 18. Ver e agarrar

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_18-ver-e-agarrar/capitulo_18.ipynb) &nbsp; [Ver o notebook](./capitulo_18.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** Como uma máquina descobre onde está um objeto e como mover o próprio braço para pegá-lo?

![À esquerda, duas posturas de um braço alcançam o mesmo ponto. À direita, a beirada de um objeto é onde o brilho dos pixels muda de repente](./imagens/aula.png)

## Uma história para começar

Pegue o copo que está ao seu lado. Pronto, levou um segundo. Agora repare no que aconteceu: os olhos localizaram o copo, o cérebro estimou a distância, escolheu ângulos para ombro, cotovelo e punho, planejou um caminho sem derrubar nada e fechou os dedos com a força adequada.

Hans Moravec observou, nos anos 1980, que é relativamente fácil fazer um computador jogar bem damas e muito difícil dar a ele a percepção e a mobilidade de uma criança de um ano. O que nos parece trivial é o que a evolução levou mais tempo para resolver. Este capítulo divide o gesto em partes que se podem calcular.

## Conceitos e definições

| Termo | O que quer dizer |
|:--|:--|
| **Junta e elo** | A articulação e o segmento rígido entre duas delas |
| **Cinemática direta** | Dos ângulos para a posição da mão |
| **Cinemática inversa** | Da posição desejada para os ângulos |
| **Espaço de trabalho** | Toda a região que a mão alcança |
| **Singularidade** | Postura em que o braço perde uma direção de movimento |
| **Pixel** | Um quadradinho da imagem, guardado como número |
| **Calibração** | Descobrir a relação entre pixels e milímetros |
| **Borda** | Lugar em que o brilho muda bruscamente |
| **Limiar** | Valor de corte que separa objeto e fundo |

## As ideias por trás das fórmulas

### 1. Seguir o braço até a mão

Um braço com dois elos de 1 m, ombro a 30° e cotovelo dobrado mais 60°, tem o segundo elo apontando para 90°. Somam-se os dois trechos, com as **equações da cinemática direta**:

```math
x = \cos 30^\circ + \cos 90^\circ = 0{,}87, \qquad y = \mathrm{sen}\, 30^\circ + \mathrm{sen}\, 90^\circ = 1{,}50
```

É como dar instruções a um pedestre: ande tanto nesta direção, depois tanto naquela. Um detalhe importante: os ângulos se **acumulam**, e os erros também. A 1 metro de distância, 1° de erro desloca a mão 17 mm.

### 2. A pergunta ao contrário

"Que ângulos me levam até ali?" é mais difícil, porque pode ter duas respostas, uma ou nenhuma. Há um triângulo formado por dois lados conhecidos (os elos) e pela distância até o alvo. A **lei dos cossenos** entrega o ângulo do cotovelo. O triângulo pode ser desenhado para cima ou para baixo, daí as duas posturas da figura. Se o alvo está mais longe que a soma dos elos, o triângulo não fecha, e o programa precisa dizer isso, em vez de devolver um número qualquer.

### 3. Mover sem trancos

Um elevador bom arranca devagar e para devagar. O percurso de quinto grau, chamado de **polinômio de mínimo solavanco**, faz com que velocidade e aceleração sejam zero no começo e no fim:

```math
s(f) = 10f^{3} - 15f^{4} + 6f^{5}
```

Aqui $`f`$ vai de 0 a 1 e indica a fração do tempo. O preço da suavidade é uma velocidade máxima quase duas vezes a média (exatamente 1,875).

Há posturas traiçoeiras. Com o braço totalmente esticado, tente mover a mão um pouco mais para fora: impossível. Perto dessas **singularidades**, pequenos deslocamentos da mão pedem giros enormes das juntas. O determinante da matriz jacobiana, quando se aproxima de zero, serve de alarme.

### 4. Por que o longe parece pequeno

Uma câmera projeta o mundo por um ponto. Um objeto de tamanho $`X`$, à distância $`Z`$, ocupa na imagem, pela **projeção perspectiva**,

```math
u = f\,\frac{X}{Z}
```

Com $`f = 800`$ pixels, uma caixa de meio metro ocupa 200 pixels a 2 m e 100 pixels a 4 m. Dividir pela distância é a essência da perspectiva. Consequência incômoda: **uma única foto não distingue** um carrinho perto de um carro longe. É preciso conhecer algo mais, como marcas de posição conhecida sobre um plano ou uma segunda câmera, que é o que fazem nossos dois olhos.

### 5. Ver é subtrair

Uma linha de pixels mostra 20, 21, 19, 20, 60, 180, 201, 199. Onde está a beirada? Onde a **diferença entre vizinhos** é grande. O computador desliza uma janelinha sobre a imagem, multiplica e soma, operação chamada **convolução**. A janelinha se chama **máscara**, ou *kernel*, em inglês. Mudando os números da janela, ela passa a borrar, realçar ou detectar contornos. As redes neurais de visão usam a mesma operação, com uma diferença: os números da janela são aprendidos.

### 6. Separar objeto de fundo

O histograma de uma foto com peças claras em fundo escuro tem dois morros. Separar os dois por um corte se chama **limiarização**. O método de Otsu, de 1979, testa todos os cortes e fica com o que deixa os dois grupos mais distintos. Não há palpite humano, e por isso ele se adapta quando a luz muda de modo uniforme.

## Por que a iluminação vale mais que o algoritmo

Um sistema de inspeção com luz bem planejada resolve com vinte linhas o que uma rede enorme não resolve com sombras e reflexos. É um princípio geral da engenharia: **melhorar a medida costuma ser mais barato que consertar o dado**. Antes de escrever código, controle a cena.

## Onde isso se usa na prática

- **Indústria:** soldagem, pintura, paletização e controle de qualidade.
- **Agricultura:** colheita seletiva e contagem de frutos.
- **Saúde:** cirurgia assistida e análise de exames por imagem.
- **Logística:** separação de encomendas e leitura de códigos.
- **Trânsito:** leitura de placas e assistência ao motorista.

## Erros comuns de quem começa

1. **Medir em pixels uma cena inclinada.** Sem corrigir a perspectiva, o fundo encolhe.
2. **Ignorar uma das soluções inversas.** Ela pode ser a única que não bate na mesa.
3. **Ajustar o limiar com uma só foto.** Teste em dias, turnos e lotes diferentes.
4. **Esquecer as pessoas ao redor.** Robôs precisam de áreas protegidas e parada de emergência.

## Importância na engenharia e nas DCNs

Robótica e visão unem geometria, mecânica, eletrônica e computação em um único artefato que age sobre o mundo.

O **art. 4º, inciso III**, trata de projetar sistemas e componentes, e o **inciso II**, de modelar com ferramentas matemáticas e computacionais. A integração de áreas atende à perspectiva **multidisciplinar** do **art. 3º**, que também cita a segurança e a saúde no trabalho. E há perguntas do **inciso VII**: câmeras filmam pessoas, e seu uso tem limites legais e éticos. Matemática, Física, Expressão Gráfica e Algoritmos e Programação são a base (**art. 9º, § 1º**).

## Teste-se

**1.** Um braço tem elos de 40 e 25 cm. Qual é o ponto mais distante que alcança? E o mais próximo da base?

**2.** Uma pessoa ocupa 300 pixels a 3 m da câmera. Quantos ocupará a 9 m?

**3.** Uma linha de pixels tem todos os valores iguais a 120. O que o detector de bordas devolve?

<details>
<summary><b>Ver respostas</b></summary>

**1.** No máximo 65 cm, com o braço esticado. No mínimo 15 cm, com ele dobrado sobre si, se as juntas permitirem.

**2.** Três vezes mais longe, três vezes menor: 100 pixels.

**3.** Zero em toda a linha. Sem mudança, não há borda.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 18.1 | Onde está a mão do robô | nada |
| 18.2 | Que ângulos levam a mão até lá | nada |
| 18.3 | Andar em linha reta, sem trancos | nada |
| 18.4 | Do pixel ao milímetro | nada |
| 18.5 | Achar a beirada de uma peça | nada |
| 18.6 | Seis arruelas, duas com defeito | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 17](../capitulo_17-dar-forma/README.md) · [Sumário](../README.md) · [Capítulo 19 →](../capitulo_19-aprender-com-a-planta/README.md)
