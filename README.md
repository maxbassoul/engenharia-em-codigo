<p align="center"><img src="./imagens/capa.png" width="300" alt="Capa do livro Engenharia em Código: Modelagem matemática, simulação e sistemas inteligentes em Python, 1ª edição, de Diego Marques de Carvalho"></p>

# Engenharia em Código

**Modelagem matemática, simulação e sistemas inteligentes em Python** · 1ª edição

Repositório de apoio ao livro **Engenharia em Código**, do Prof. Dr. Diego Marques de Carvalho. Aqui estão os notebooks de todos os capítulos e, para cada um deles, uma aula escrita para quem está começando.

**Para quem é:** estudantes de engenharia de qualquer habilitação, professores que procuram material pronto para a sala e curiosos que nunca programaram. Não é preciso saber Python para começar. É preciso ter disposição para errar um palpite e descobrir por quê.

**Licença:** códigos de uso educacional. [Veja o que é permitido na licença](./LICENSE.md).

[Como usar](#como-usar) · [Sumário](#sumário) · [Fundamentos didáticos](#fundamentos-didáticos) · [Relação com as DCNs](#relação-com-as-dcns-de-engenharia) · [Para professores](#para-professores)

## O que há aqui

Cada capítulo tem a sua pasta, com três coisas:

| Arquivo | Para que serve | Quando usar |
|:--|:--|:--|
| `README.md` | **A aula.** Contexto, conceitos, fórmulas explicadas, aplicações, erros comuns e perguntas | Antes do notebook |
| `capitulo_XX.ipynb` | **A prática.** Problemas resolvidos em código comentado, linha por linha | Depois da aula |
| `imagens/` | As figuras da aula | Durante a leitura |

A aula **não repete** o notebook nem o livro. Ela usa outros exemplos e outras histórias para chegar às mesmas ideias, porque um conceito só está aprendido quando você o reconhece fora do lugar em que o viu pela primeira vez.

## O mapa da jornada

![Mapa com cinco etapas: Linguagem, Rigor, Método, Fenômenos e Sistemas, e os 21 capítulos distribuídos entre elas](./imagens/mapa-da-jornada.png)

A divisão em cinco partes é uma sugestão de leitura deste repositório. A ordem não é obrigatória, mas ajuda: primeiro se aprende a falar com o computador, depois a desconfiar dele, em seguida a resolver o que não tem fórmula, e só então se entra nas áreas da engenharia e nos sistemas que juntam todas.

## Como usar

![Ciclo de estudo em cinco passos: perguntar, entender, prever, executar e mexer](./imagens/ciclo-de-estudo.png)

O passo que quase todo mundo pula é o terceiro, **prever**. É o mais importante. Diga o que espera ver antes de executar a célula. Se acertar, ganhou confiança. Se errar, acabou de descobrir exatamente o que precisa estudar.

### Opção 1: no navegador, sem instalar nada

1. Escolha um capítulo no [sumário](#sumário) e clique em **Colab**.
2. Entre com uma conta Google.
3. Execute a primeira célula de código, a de **preparação**. Ela instala o que faltar.
4. Siga em ordem, com **Shift+Enter**.

### Opção 2: no seu computador

Com Python 3.10 ou mais novo e Git instalados:

```bash
git clone https://github.com/maxbassoul/engenharia-em-codigo.git
cd engenharia-em-codigo
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```

### Se algo der errado

| O que aconteceu | O que fazer |
|:--|:--|
| `ModuleNotFoundError` | Execute a célula de preparação |
| `NameError: name ... is not defined` | Um código anterior não foi executado. A tabela no fim de cada aula mostra as dependências |
| O gráfico não aparece | Reinicie a sessão e execute tudo de novo, do início |
| O número difere na última casa | É normal. A aula 2 explica o motivo |

## Sumário

### Parte 1. Linguagem: pensar com o computador

| Nº | Aula | A pergunta que ela responde | Prática |
|:-:|:--|:--|:--|
| 1 | [O mapa da mina](./capitulo_01-mapa-da-mina/README.md) | Como transformar uma situação do mundo real em algo que um computador consegue calcular, sem perder a confiança no resultado? | [notebook](./capitulo_01-mapa-da-mina/capitulo_01.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_01-mapa-da-mina/capitulo_01.ipynb) |
| 2 | [O computador como calculadora de engenheiro](./capitulo_02-calculadora-de-engenheiro/README.md) | Se o computador nunca se cansa e nunca se distrai, por que ele erra contas simples? | [notebook](./capitulo_02-calculadora-de-engenheiro/capitulo_02.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_02-calculadora-de-engenheiro/capitulo_02.ipynb) |
| 3 | [Decidir, repetir, nomear](./capitulo_03-decidir-repetir-nomear/README.md) | Que três ideias bastam para escrever qualquer programa, de uma geladeira a uma sonda espacial? | [notebook](./capitulo_03-decidir-repetir-nomear/capitulo_03.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_03-decidir-repetir-nomear/capitulo_03.ipynb) |
| 4 | [Dados que contam histórias](./capitulo_04-dados-que-contam-historias/README.md) | Como ouvir o que os dados dizem sem ser enganado pelo que eles escondem? | [notebook](./capitulo_04-dados-que-contam-historias/capitulo_04.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_04-dados-que-contam-historias/capitulo_04.ipynb) |
| 5 | [Vetores e gráficos](./capitulo_05-vetores-e-graficos/README.md) | Por que um desenho bem feito mostra em um segundo o que uma tabela esconde por horas? | [notebook](./capitulo_05-vetores-e-graficos/capitulo_05.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_05-vetores-e-graficos/capitulo_05.ipynb) |

### Parte 2. Rigor: saber se está certo

| Nº | Aula | A pergunta que ela responde | Prática |
|:-:|:--|:--|:--|
| 6 | [A prova simbólica](./capitulo_06-prova-simbolica/README.md) | Como ter certeza de que uma fórmula está certa antes de colocar nela o primeiro número? | [notebook](./capitulo_06-prova-simbolica/capitulo_06.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_06-prova-simbolica/capitulo_06.ipynb) |
| 7 | [As unidades não mentem](./capitulo_07-unidades-e-dimensoes/README.md) | Quanto de uma lei da física dá para descobrir sem fazer nenhum experimento, só olhando as unidades? | [notebook](./capitulo_07-unidades-e-dimensoes/capitulo_07.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_07-unidades-e-dimensoes/capitulo_07.ipynb) |
| 8 | [Código em que se pode confiar](./capitulo_08-codigo-confiavel/README.md) | O que separa um programa que funciona hoje, na sua máquina, de um programa a que se pode confiar uma fábrica? | [notebook](./capitulo_08-codigo-confiavel/capitulo_08.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_08-codigo-confiavel/capitulo_08.ipynb) |

### Parte 3. Método: resolver o que não tem fórmula

| Nº | Aula | A pergunta que ela responde | Prática |
|:-:|:--|:--|:--|
| 9 | [Raízes, integrais e o futuro](./capitulo_09-raizes-integrais-e-futuro/README.md) | O que fazer quando a equação existe, a resposta existe e nenhuma fórmula consegue chegar até ela? | [notebook](./capitulo_09-raizes-integrais-e-futuro/capitulo_09.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_09-raizes-integrais-e-futuro/capitulo_09.ipynb) |
| 10 | [O melhor possível](./capitulo_10-o-melhor-possivel/README.md) | Quando existem milhões de alternativas, como encontrar a melhor sem examinar todas? | [notebook](./capitulo_10-o-melhor-possivel/capitulo_10.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_10-o-melhor-possivel/capitulo_10.ipynb) |
| 11 | [Quanto eu não sei](./capitulo_11-quanto-eu-nao-sei/README.md) | Por que uma medida sem margem de dúvida diz menos do que uma medida que confessa a própria ignorância? | [notebook](./capitulo_11-quanto-eu-nao-sei/capitulo_11.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_11-quanto-eu-nao-sei/capitulo_11.ipynb) |

### Parte 4. Fenômenos: aplicar às áreas

| Nº | Aula | A pergunta que ela responde | Prática |
|:-:|:--|:--|:--|
| 12 | [Dividir para sustentar](./capitulo_12-dividir-para-sustentar/README.md) | Como prever o comportamento de uma ponte inteira conhecendo apenas o comportamento de um pedacinho dela? | [notebook](./capitulo_12-dividir-para-sustentar/capitulo_12.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_12-dividir-para-sustentar/capitulo_12.ipynb) |
| 13 | [O calor e a água](./capitulo_13-calor-e-agua/README.md) | Por que uma chaleira esfria, um cano estala e uma geladeira gasta mais no verão, se são coisas tão diferentes? | [notebook](./capitulo_13-calor-e-agua/capitulo_13.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_13-calor-e-agua/capitulo_13.ipynb) |
| 14 | [A corrente e o sinal](./capitulo_14-corrente-e-sinal/README.md) | Como a mesma eletricidade consegue fazer duas coisas tão diferentes: mover uma máquina e carregar uma mensagem? | [notebook](./capitulo_14-corrente-e-sinal/capitulo_14.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_14-corrente-e-sinal/capitulo_14.ipynb) |
| 15 | [Medir, comparar, corrigir](./capitulo_15-medir-comparar-corrigir/README.md) | Por que tentar corrigir um erro com muita pressa quase sempre piora a situação? | [notebook](./capitulo_15-medir-comparar-corrigir/capitulo_15.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_15-medir-comparar-corrigir/capitulo_15.ipynb) |

### Parte 5. Sistemas: integrar tudo

| Nº | Aula | A pergunta que ela responde | Prática |
|:-:|:--|:--|:--|
| 16 | [A fábrica que conversa](./capitulo_16-fabrica-que-conversa/README.md) | Como máquinas de fabricantes e épocas diferentes trabalham juntas sem se atropelar? | [notebook](./capitulo_16-fabrica-que-conversa/capitulo_16.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_16-fabrica-que-conversa/capitulo_16.ipynb) |
| 17 | [Dar forma](./capitulo_17-dar-forma/README.md) | Como descrever uma forma, com toda a sua beleza e complicação, usando apenas números? | [notebook](./capitulo_17-dar-forma/capitulo_17.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_17-dar-forma/capitulo_17.ipynb) |
| 18 | [Ver e agarrar](./capitulo_18-ver-e-agarrar/README.md) | Como uma máquina descobre onde está um objeto e como mover o próprio braço para pegá-lo? | [notebook](./capitulo_18-ver-e-agarrar/capitulo_18.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_18-ver-e-agarrar/capitulo_18.ipynb) |
| 19 | [Aprender com a planta](./capitulo_19-aprender-com-a-planta/README.md) | O que significa dizer que uma máquina "aprendeu", e quando se deve acreditar nela? | [notebook](./capitulo_19-aprender-com-a-planta/capitulo_19.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_19-aprender-com-a-planta/capitulo_19.ipynb) |
| 20 | [Conversar com a máquina](./capitulo_20-conversar-com-a-maquina/README.md) | Uma máquina que escreve tão bem entende o que diz? E o que devemos permitir que ela faça? | [notebook](./capitulo_20-conversar-com-a-maquina/capitulo_20.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_20-conversar-com-a-maquina/capitulo_20.ipynb) |
| 21 | [O gêmeo digital](./capitulo_21-gemeo-digital/README.md) | Como manter, dentro do computador, uma cópia viva de um equipamento, que erre junto com ele e aprenda com cada medida? | [notebook](./capitulo_21-gemeo-digital/capitulo_21.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_21-gemeo-digital/capitulo_21.ipynb) |

### Apoio

| Nº | Aula | A pergunta que ela responde | Prática |
|:-:|:--|:--|:--|
| R | [Códigos das respostas](./respostas/README.md) | O gabarito serve para conferir ou para aprender? | [notebook](./respostas/respostas.ipynb) · [Colab](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/respostas/respostas.ipynb) |

## Uma amostra das aulas

| | |
|:-:|:-:|
| ![Aula 5: amostragem e eixos de gráfico](./capitulo_05-vetores-e-graficos/imagens/aula.png) | ![Aula 12: ressonância e concentração de tensão](./capitulo_12-dividir-para-sustentar/imagens/aula.png) |
| **Aula 5.** Como poucas medidas criam um sinal que não existe | **Aula 12.** Por que o ritmo importa tanto quanto a força |
| ![Aula 15: malha fechada e ajustes de controle](./capitulo_15-medir-comparar-corrigir/imagens/aula.png) | ![Aula 21: gêmeo digital e fusão de estimativas](./capitulo_21-gemeo-digital/imagens/aula.png) |
| **Aula 15.** Por que a pressa em corrigir piora o erro | **Aula 21.** Como duas opiniões incertas formam uma melhor |

## Fundamentos didáticos

As aulas deste repositório seguem escolhas apoiadas em pesquisa sobre aprendizagem. Conhecê-las ajuda a aproveitar melhor o material e a adaptá-lo.

| Escolha | Como aparece aqui | Em que se apoia |
|:--|:--|:--|
| **Começar por um problema** | Toda aula abre com uma pergunta e uma história antes de qualquer fórmula | Freire e a pergunta como origem do conhecimento |
| **Ligar o novo ao conhecido** | Contas bancárias explicam derivadas, geladeiras explicam histerese | Ausubel e a aprendizagem significativa |
| **Reduzir a carga da memória** | Exemplos resolvidos, uma ideia por vez, símbolos definidos perto de onde são usados | Sweller e a teoria da carga cognitiva |
| **Juntar palavra e imagem** | Cada aula tem uma figura que carrega parte da explicação | Mayer e a aprendizagem multimídia |
| **Prever antes de executar** | O ciclo de estudo e a chamada para o notebook | O modelo PRIMM para o ensino de programação |
| **Lembrar em vez de reler** | "Teste-se", com respostas escondidas até você tentar | Roediger e Karpicke e a prática de recuperação |
| **Apoiar e depois retirar o apoio** | Da explicação ao código comentado, e dele à modificação livre | Vygotsky e a zona de desenvolvimento proximal |
| **Aprender fazendo** | A aula prepara, e a prática acontece no notebook | Freeman e colaboradores, sobre aprendizagem ativa em ciências e engenharia |

Duas atitudes atravessam todo o material. A primeira é que **errar é parte do método**: cada aula lista os erros comuns como etapas esperadas do caminho. A segunda é que **todo resultado precisa de uma conferência independente**, seja pelas unidades, por um caso de resposta conhecida ou por outro método.

<details>
<summary><b>Referências</b></summary>

- AUSUBEL, D. P. *Educational Psychology: A Cognitive View*. Holt, Rinehart and Winston, 1968.
- FREEMAN, S. et al. Active learning increases student performance in science, engineering, and mathematics. *PNAS*, v. 111, n. 23, p. 8410-8415, 2014.
- FREIRE, P.; FAUNDEZ, A. *Por uma pedagogia da pergunta*. Paz e Terra, 1985.
- MAYER, R. E. *Multimedia Learning*. Cambridge University Press, 2001.
- ROEDIGER, H. L.; KARPICKE, J. D. Test-enhanced learning. *Psychological Science*, v. 17, n. 3, p. 249-255, 2006.
- SENTANCE, S.; WAITE, J.; KALLIA, M. Teaching computer programming with PRIMM: a sociocultural perspective. *Computer Science Education*, v. 29, n. 2-3, p. 136-176, 2019.
- SWELLER, J. Cognitive load during problem solving: effects on learning. *Cognitive Science*, v. 12, n. 2, p. 257-285, 1988.
- VYGOTSKY, L. S. *A formação social da mente*. Martins Fontes, 1984.

</details>

## Relação com as DCNs de Engenharia

As Diretrizes Curriculares Nacionais dos cursos de graduação em Engenharia estão na [Resolução CNE/CES nº 2, de 24 de abril de 2019](https://abmes.org.br/legislacoes/detalhe/2764/resolucao-cne-ces-n-2), alterada pela [Resolução CNE/CES nº 1, de 26 de março de 2021](https://abmes.org.br/legislacoes/resolucao-cne-ces-no-1-3492), que incluiu o Desenho Universal entre os conteúdos básicos. Elas organizam a formação por **competências**: importa o que o egresso consegue fazer com o que sabe.

A tabela resume, em palavras nossas, as competências gerais do art. 4º e aponta as aulas em que cada uma é mais trabalhada. Todas as aulas têm uma seção própria sobre o assunto.

| Art. 4º | Competência, em resumo | Aulas em destaque |
|:-:|:--|:--|
| I | Formular o problema considerando o usuário e o contexto | [1](./capitulo_01-mapa-da-mina/README.md), [4](./capitulo_04-dados-que-contam-historias/README.md), [16](./capitulo_16-fabrica-que-conversa/README.md) |
| II | Modelar fenômenos, prever resultados, experimentar e validar | [1](./capitulo_01-mapa-da-mina/README.md), [6](./capitulo_06-prova-simbolica/README.md), [7](./capitulo_07-unidades-e-dimensoes/README.md), [9](./capitulo_09-raizes-integrais-e-futuro/README.md), [11](./capitulo_11-quanto-eu-nao-sei/README.md), [21](./capitulo_21-gemeo-digital/README.md) |
| III | Conceber e projetar soluções viáveis técnica e economicamente | [3](./capitulo_03-decidir-repetir-nomear/README.md), [10](./capitulo_10-o-melhor-possivel/README.md), [12](./capitulo_12-dividir-para-sustentar/README.md), [13](./capitulo_13-calor-e-agua/README.md), [17](./capitulo_17-dar-forma/README.md), [18](./capitulo_18-ver-e-agarrar/README.md) |
| IV | Implantar, supervisionar, controlar e avaliar impactos | [8](./capitulo_08-codigo-confiavel/README.md), [13](./capitulo_13-calor-e-agua/README.md), [15](./capitulo_15-medir-comparar-corrigir/README.md), [16](./capitulo_16-fabrica-que-conversa/README.md), [21](./capitulo_21-gemeo-digital/README.md) |
| V | Comunicar-se por escrito, oralmente e com gráficos | [5](./capitulo_05-vetores-e-graficos/README.md), [17](./capitulo_17-dar-forma/README.md), [21](./capitulo_21-gemeo-digital/README.md) |
| VI | Trabalhar em equipes multidisciplinares | [8](./capitulo_08-codigo-confiavel/README.md), [16](./capitulo_16-fabrica-que-conversa/README.md) |
| VII | Aplicar a legislação e agir com ética | [4](./capitulo_04-dados-que-contam-historias/README.md), [8](./capitulo_08-codigo-confiavel/README.md), [12](./capitulo_12-dividir-para-sustentar/README.md), [14](./capitulo_14-corrente-e-sinal/README.md), [20](./capitulo_20-conversar-com-a-maquina/README.md) |
| VIII | Aprender com autonomia e lidar com contextos complexos | [9](./capitulo_09-raizes-integrais-e-futuro/README.md), [19](./capitulo_19-aprender-com-a-planta/README.md), [20](./capitulo_20-conversar-com-a-maquina/README.md) e [Respostas](./respostas/README.md) |

Entre os conteúdos básicos do art. 9º, § 1º, o repositório trabalha com mais frequência Algoritmos e Programação, Matemática, Física, Estatística, Informática, Eletricidade, Fenômenos de Transporte, Mecânica dos Sólidos, Expressão Gráfica e Administração e Economia. O material apoia o desenvolvimento dessas competências e não substitui o projeto pedagógico de cada curso nem as atividades de laboratório que as diretrizes exigem.

## Trilhas por interesse

Quem tem pressa pode seguir uma trilha. Todas supõem as aulas [1](./capitulo_01-mapa-da-mina/README.md) a [5](./capitulo_05-vetores-e-graficos/README.md).

| Se o seu interesse é | Siga |
|:--|:--|
| Civil e estruturas | [6](./capitulo_06-prova-simbolica/README.md), [7](./capitulo_07-unidades-e-dimensoes/README.md), [9](./capitulo_09-raizes-integrais-e-futuro/README.md), [12](./capitulo_12-dividir-para-sustentar/README.md), [17](./capitulo_17-dar-forma/README.md) |
| Mecânica e térmica | [7](./capitulo_07-unidades-e-dimensoes/README.md), [9](./capitulo_09-raizes-integrais-e-futuro/README.md), [10](./capitulo_10-o-melhor-possivel/README.md), [12](./capitulo_12-dividir-para-sustentar/README.md), [13](./capitulo_13-calor-e-agua/README.md), [15](./capitulo_15-medir-comparar-corrigir/README.md) |
| Elétrica e eletrônica | [6](./capitulo_06-prova-simbolica/README.md), [9](./capitulo_09-raizes-integrais-e-futuro/README.md), [14](./capitulo_14-corrente-e-sinal/README.md), [15](./capitulo_15-medir-comparar-corrigir/README.md), [16](./capitulo_16-fabrica-que-conversa/README.md) |
| Produção e gestão | [8](./capitulo_08-codigo-confiavel/README.md), [10](./capitulo_10-o-melhor-possivel/README.md), [11](./capitulo_11-quanto-eu-nao-sei/README.md), [16](./capitulo_16-fabrica-que-conversa/README.md), [19](./capitulo_19-aprender-com-a-planta/README.md) |
| Química e ambiental | [7](./capitulo_07-unidades-e-dimensoes/README.md), [9](./capitulo_09-raizes-integrais-e-futuro/README.md), [10](./capitulo_10-o-melhor-possivel/README.md), [11](./capitulo_11-quanto-eu-nao-sei/README.md), [13](./capitulo_13-calor-e-agua/README.md), [15](./capitulo_15-medir-comparar-corrigir/README.md) |
| Computação e mecatrônica | [8](./capitulo_08-codigo-confiavel/README.md), [15](./capitulo_15-medir-comparar-corrigir/README.md), [16](./capitulo_16-fabrica-que-conversa/README.md), [18](./capitulo_18-ver-e-agarrar/README.md), [19](./capitulo_19-aprender-com-a-planta/README.md), [20](./capitulo_20-conversar-com-a-maquina/README.md), [21](./capitulo_21-gemeo-digital/README.md) |

## Para professores

- **Aula invertida.** Peça a leitura da aula em casa e a resposta escrita da pergunta de abertura. Use o encontro para o notebook.
- **Previsão coletiva.** Projete o código sem executar e recolha palpites. A discussão entre palpites diferentes costuma ensinar mais que o resultado.
- **Mudança controlada.** Proponha alterar um único valor e explicar o efeito com base na fórmula, não só na saída.
- **Avaliação.** As questões do "Teste-se" podem ser adaptadas com outros números. As tabelas das DCNs ajudam a registrar as competências no plano de ensino.

Sugestão de ritmo para um semestre de 18 semanas: uma aula por semana, da 1 à 15, e três semanas para um projeto que use uma das aulas 16 a 21.

## Organização das pastas

```text
engenharia-em-codigo/
├── README.md
├── requirements.txt
├── imagens/                     figuras desta página
├── ferramentas/gerar_figuras.py código que desenha os gráficos das aulas
├── capitulo_01-mapa-da-mina/
├── capitulo_02-calculadora-de-engenheiro/
├── capitulo_03-decidir-repetir-nomear/
├── capitulo_04-dados-que-contam-historias/
├── capitulo_05-vetores-e-graficos/
├── capitulo_06-prova-simbolica/
├── capitulo_07-unidades-e-dimensoes/
├── capitulo_08-codigo-confiavel/
├── capitulo_09-raizes-integrais-e-futuro/
├── capitulo_10-o-melhor-possivel/
├── capitulo_11-quanto-eu-nao-sei/
├── capitulo_12-dividir-para-sustentar/
├── capitulo_13-calor-e-agua/
├── capitulo_14-corrente-e-sinal/
├── capitulo_15-medir-comparar-corrigir/
├── capitulo_16-fabrica-que-conversa/
├── capitulo_17-dar-forma/
├── capitulo_18-ver-e-agarrar/
├── capitulo_19-aprender-com-a-planta/
├── capitulo_20-conversar-com-a-maquina/
├── capitulo_21-gemeo-digital/
└── respostas/                   códigos das respostas do livro
```

Os gráficos das aulas são gerados por código. Para refazê-los: `python ferramentas/gerar_figuras.py`. A capa e sete desenhos explicativos (nas aulas dos capítulos 2, 5, 8, 13, 17, 20 e 21) são os mesmos do livro e já vêm prontos, em `imagens/`.

## Aviso de uso responsável

Os exemplos têm finalidade didática. Valores de projeto real dependem de normas técnicas vigentes, de dados do local e de profissional habilitado. Não use estes códigos, sem verificação, em equipamentos, instalações ou decisões de segurança.

## Autor

**Prof. Dr. Diego Marques de Carvalho** é professor de inteligência artificial, ciência de dados e programação, doutor em Ensino e História das Ciências e da Matemática e mestre em Ciência da Computação pela UFABC. [Perfil no GitHub](https://github.com/maxbassoul)

Encontrou um erro ou tem uma sugestão? Abra uma [*issue*](https://github.com/maxbassoul/engenharia-em-codigo/issues), dizendo o capítulo, o código e o que esperava ver.
