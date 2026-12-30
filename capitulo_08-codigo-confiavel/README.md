[← Capítulo 7](../capitulo_07-unidades-e-dimensoes/README.md) · [Sumário](../README.md) · [Capítulo 9 →](../capitulo_09-raizes-integrais-e-futuro/README.md)

# Capítulo 8. Código em que se pode confiar

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maxbassoul/engenharia-em-codigo/blob/main/capitulo_08-codigo-confiavel/capitulo_08.ipynb) &nbsp; [Ver o notebook](./capitulo_08.ipynb)

<sub>Códigos de uso educacional. [Veja o que é permitido na licença](../LICENSE.md).</sub>

> **Pergunta da aula.** O que separa um programa que funciona hoje, na sua máquina, de um programa a que se pode confiar uma fábrica?

![À esquerda, a chance de encontrar uma falha cresce com o número de testes e é pequena para falhas raras. À direita, cinco camadas de confiança: contrato, teste, histórico, autenticação e configuração](./imagens/aula.png)

## Uma história para começar

Em 1º de agosto de 2012, a corretora americana Knight Capital colocou no ar uma atualização de software. Um dos servidores ficou com código antigo, que ninguém usava havia anos e que voltou a ser acionado. Em cerca de 45 minutos, o sistema enviou uma enxurrada de ordens indevidas, e o prejuízo passou de 400 milhões de dólares.

Os programadores eram experientes. O que faltou foi **processo**: conferência da instalação, remoção do que não se usa, um freio automático. Confiança em software não é um talento individual. É um conjunto de hábitos que supõe que pessoas competentes erram.

## Conceitos e definições

| Termo | O que quer dizer | Equivalente fora do computador |
|:--|:--|:--|
| **Contrato** | O que a função exige receber e promete devolver | Especificação de compra |
| **Validação de entrada** | Recusa de dados absurdos antes de usá-los, base da **programação defensiva** | Inspeção de recebimento |
| **Teste automatizado** | Programa que verifica outro programa | Ensaio de qualidade |
| **Controle de versão** | Histórico de quem mudou o quê e quando | Livro de ocorrências da obra |
| **Função de resumo (*hash*)** | Impressão digital de um conteúdo | Lacre numerado |
| **Autenticação** | Prova de quem enviou a mensagem | Assinatura reconhecida |
| **Injeção** | Ataque em que um dado é tratado como ordem | Bilhete falso no meio dos documentos |

## As ideias por trás das fórmulas

### 1. Quanto preciso testar?

Se uma falha aparece com probabilidade $`q`$ a cada uso, a chance de **não** a ver em $`n`$ testes é $`(1-q)`$ multiplicado por si mesmo $`n`$ vezes. A chance de vê-la é o que falta para 1, a **regra da probabilidade complementar**:

```math
P(\text{ver a falha}) = 1 - (1 - q)^{n}
```

Para uma falha que ocorre 1 vez em 100, dez testes a revelam em apenas 9,6% dos casos. Com cem testes, chega-se a 63%, e ainda sobra mais de um terço de chance de ela passar. A lição é que **testar ao acaso não basta**: é preciso escolher os casos de fronteira, como zero, vazio, máximo e negativo, onde os defeitos moram.

### 2. Procurar cortando ao meio

Pense em um número entre 1 e 1 000 000. Quantas perguntas de sim ou não são necessárias para descobri-lo? Cada boa pergunta elimina metade. É a **busca binária**:

```math
\text{perguntas} = \lceil \log_{2} N \rceil
```

O logaritmo na base 2 responde "quantas vezes posso dividir por 2 até sobrar 1". Para um milhão, são só **20**. Os colchetes sem a parte de baixo indicam arredondamento para cima. É assim que se acha, entre milhares de versões, aquela que introduziu um defeito.

### 3. A impressão digital

Uma função *hash* transforma qualquer texto em um código de tamanho fixo. Mude um caractere e o código muda por completo. Veja o começo do SHA-256 de dois textos quase iguais:

| Texto | Primeiros 16 caracteres |
|:--|:--|
| `pressao=150` | `a3f00b8494b7e676` |
| `pressao=151` | `3c21b713ebcd5d12` |

Se cada registro inclui a impressão digital do anterior, os registros formam uma corrente. Alterar o terceiro invalida o quarto, o quinto e todos os seguintes. Nada impede a adulteração, mas ela **deixa marcas**.

![Duas versões encadeadas. No histórico verdadeiro, a digital da versão 1 é igual à anotada na versão 2. Quando alguém altera a versão 1, as duas ficam diferentes](./imagens/corrente-de-digitais.png)

No desenho de baixo, alguém trocou 150 por 190. A digital da versão 1 mudou, e a versão 2 continua com a antiga anotada.

### 4. Lacre com segredo

O *hash* sozinho mostra que o texto mudou, porém qualquer um sabe calculá-lo. Para provar a **origem**, mistura-se ao texto uma chave que só os dois lados conhecem. Esse é o HMAC. Quem não tem a chave não consegue produzir o lacre certo, mesmo lendo todas as mensagens. Na hora de conferir, a comparação deve gastar sempre o mesmo tempo. Se parasse na primeira letra errada, um invasor mediria essa diferença e descobriria o lacre aos poucos, no chamado **ataque de temporização**.

## Por que separar dado de ordem

Imagine ditar uma carta a um secretário que obedece a tudo o que ouve. Você dita: "Prezado senhor, jogue fora o arquivo". Ele escreve ou joga fora? A injeção de SQL explora essa confusão: o sistema cola o que o usuário digitou no meio de um comando, e parte do dado vira instrução. A defesa é estrutural: enviar o comando por um canal e o dado por outro, de modo que o dado **nunca** possa ser executado. O mesmo princípio reaparece no capítulo 20, com assistentes de inteligência artificial.

## Onde isso se usa na prática

- **Equipamentos médicos e aviões:** normas exigem testes documentados e rastreáveis.
- **Automação:** comandos para máquinas precisam de autenticação e de limites de faixa.
- **Internet:** toda atualização de celular é verificada por assinatura digital.
- **Projetos em equipe:** o Git é usado por dezenas de pessoas no mesmo código, sem que uma apague o trabalho da outra.
- **Auditoria:** registros encadeados mostram se um laudo foi alterado.

## Erros comuns de quem começa

1. **Testar só o caminho feliz.** O usuário vai digitar letras no campo de idade.
2. **Esconder erros.** Um `except` que ignora tudo é um alarme com o fio cortado.
3. **Guardar senha no código.** Quem recebe o arquivo recebe a senha, e o histórico do Git nunca esquece.
4. **Confiar em dados porque vieram "de dentro".** Sensores falham e redes internas são invadidas.

## Importância na engenharia e nas DCNs

Hoje o software freia carros, dosa remédios e abre comportas. Um defeito em código é um defeito de engenharia, com as mesmas consequências e a mesma responsabilidade.

O **art. 4º, inciso VII**, trata de conhecer e aplicar com **ética** a legislação e de avaliar impactos sobre a sociedade. O **inciso VI**, de trabalhar em equipe, ganha forma concreta no controle de versão, e o **inciso IV** cobre a implantação e a supervisão das soluções. No Brasil, a Lei Geral de Proteção de Dados acrescenta deveres quando há informações pessoais. Algoritmos e Programação e Informática são os conteúdos básicos correspondentes (**art. 9º, § 1º**).

## Teste-se

**1.** Uma função calcula a média de uma lista. Cite três casos de fronteira que você testaria.

**2.** Quantos testes a busca pela metade precisa para achar a versão defeituosa entre 4 000?

**3.** Um arquivo veio com o *hash* publicado no mesmo site de onde você o baixou. Isso protege contra um invasor que controle o site?

<details>
<summary><b>Ver respostas</b></summary>

**1.** Lista vazia, lista com um só elemento e lista com valor ausente ou não numérico. Outros bons casos: valores todos iguais e números muito grandes.

**2.** $`\log_2 4000 \approx 11{,}97`$, então 12 testes.

**3.** Não. Ele trocaria o arquivo e o *hash*. Protege contra erros de transmissão. Contra o invasor é preciso uma assinatura baseada em uma chave que ele não possua.

</details>

## Agora, ao notebook

Você já tem as ideias. No notebook, elas aparecem em outros problemas, com código comentado. Antes de executar cada célula, diga em voz alta o que espera ver.

| Código | Título | Executar antes |
|:-:|:--|:--|
| 8.1 | O contador que dava a volta | nada |
| 8.2 | Uma função que desconfia | nada |
| 8.3 | Cinco testes e duas versões | nada |
| 8.4 | Um histórico que não aceita rasura | nada |
| 8.5 | A caçada ao defeito | nada |
| 8.6 | Uma ordem com lacre | nada |
| 8.7 | A pergunta que virou ordem | nada |
| 8.8 | Um programa pronto para crescer | nada |

Todos dependem da célula de **preparação**, no início do notebook.

---

[← Capítulo 7](../capitulo_07-unidades-e-dimensoes/README.md) · [Sumário](../README.md) · [Capítulo 9 →](../capitulo_09-raizes-integrais-e-futuro/README.md)
