# Modelagem do Banco de Dados do domínio de Quadro e Tarefa

## Descrição Geral
O domínio de **Quadro** e **Tarefa** representa a estrutura responsável pela organização das atividades dentro de uma **Agenda**. A modelagem permite que cada cliente organize suas atividades por meio de Quadros, que agrupam e ordenam as Tarefas conforme a necessidade.

A estrutura é composta por duas entidades principais, **Quadro** e **Tarefa**, que possuem atributos próprios e relacionamentos de dependência entre si. Ambas seguem o mapeamento por classe concreta dos atributos da classe abstrata **Banner** (`titulo`, `descricao`, `cor` e `imagem_capa`), e pela classe Mixin **TimestampMixin** (`data_criacao` e `data_atualizacao`) da mesma forma que **Agenda**.

---

## MER TEXTUAL

### Quadro
Representa uma estrutura de organização pertencente a uma Agenda, responsável por agrupar e organizar um conjunto de Tarefas.

**Atributos:**
- `id`: chave primária, responsável pela identificação única do quadro.
- `agenda_id`: chave estrangeira obrigatória que referencia a Agenda à qual o quadro pertence.
- `ordem`: posição de ordenação do quadro dentro da Agenda, obrigatória e única por agenda.
- `titulo`: título do quadro (obrigatório).
- `descricao`: descrição do quadro.
- `cor`: identificação visual do quadro.
- `imagem_capa`: imagem de capa do quadro.
- `data_criacao`: timestamp de criação do registro (obrigatório, padrão "agora").
- `data_atualizacao`: timestamp da última atualização do registro, nulo até a primeira alteração.

### Tarefa
Representa uma atividade individual pertencente a um Quadro, permitindo registrar informações, acompanhar seu estado de conclusão e controlar seus prazos.

**Atributos:**
- `id`: chave primária, responsável pela identificação única da tarefa.
- `quadro_id`: chave estrangeira obrigatória que referencia o Quadro ao qual a tarefa pertence.
- `ordem`: posição de ordenação da tarefa dentro do quadro (obrigatória).
- `titulo`: título da tarefa (obrigatório).
- `descricao`: descrição da tarefa.
- `cor`: identificação visual da tarefa.
- `imagem_capa`: imagem de capa da tarefa.
- `prioridade`: nível de urgência atribuído à tarefa (obrigatório).
- `concluida`: indicador booleano que representa o estado de conclusão da tarefa (obrigatório).
- `data_limite`: data e horário estabelecidos para a conclusão da tarefa (obrigatório).
- `data_criacao`: timestamp de criação do registro (obrigatório, padrão "agora").
- `data_atualizacao`: timestamp da última atualização do registro, nulo até a primeira alteração.

#### Prioridade
A prioridade representa os níveis de urgência disponíveis para classificação das tarefas. Ela, por si só, não constitui uma entidade, mas é um atributo com comportamento particular devido a sua origem em programação orientada a objetos.

Os valores definidos para ela são:
- `BAIXA`
- `MEDIA`
- `ALTA`
- `CRITICA`

Esse atributo pode ser armazenado diretamente na tabela **Tarefa**, utilizando os valores definidos pela enumeração, sem a necessidade de uma tabela independente para sua representação.

---

## Relacionamentos e Regras de Integridade

### Cardinalidades (mín, máx)
| Entidade | Relacionamento | Entidade |
| :--- | :--- | :--- |
| Agenda (1,N) | possui | Quadro (1,1) |
| Quadro (0,N) | contém | Tarefa (1,1) |

### Agenda e Quadro
- Uma Agenda possui obrigatoriamente um ou mais Quadros (`1:N`).
- Cada Quadro pertence a exatamente uma Agenda (`N:1`).
- A tabela **Quadro** possui a coluna `agenda_id` como chave estrangeira obrigatória, referenciando a tabela **Agenda**.
- A exclusão de uma Agenda implica a exclusão de seus respectivos Quadros, por meio de exclusão em cascata (`ON DELETE CASCADE`).

### Quadro e Tarefa
- Um Quadro pode possuir zero ou várias Tarefas (`1:N`).
- Cada Tarefa pertence obrigatoriamente a exatamente um Quadro (`N:1`).
- A tabela **Tarefa** possui a coluna `quadro_id` como chave estrangeira obrigatória, referenciando a tabela **Quadro**.
- A exclusão de um Quadro implica a exclusão de suas respectivas Tarefas, por meio de exclusão em cascata (`ON DELETE CASCADE`).
- A ordenação das tarefas é independente para cada quadro.

### Restrições de Integridade
- Os campos `id` das duas entidades são definidos como chaves primárias (`PK`).
- Os campos `agenda_id` e `quadro_id` são definidos como chaves estrangeiras (`FK`) e não aceitam valor nulo (`NN`).
- A tabela **Quadro** possui a restrição composta `UNIQUE (agenda_id, ordem)`, garantindo que não existam quadros com a mesma posição dentro da mesma agenda e permitindo que agendas diferentes usem a mesma posição.
- Os campos `agenda_id`, `ordem` e `titulo` (Quadro) e `quadro_id`, `ordem`, `titulo`, `prioridade`, `concluida` e `data_limite` (Tarefa) são obrigatórios (`NN`).
- O atributo `prioridade` deve aceitar somente os valores definidos para a enumeração **Prioridade**.
- O atributo `concluida` deve armazenar valores booleanos.
- O atributo `data_criacao` é obrigatório e recebe como padrão o momento da criação do registro.
- O atributo `data_atualizacao` permanece nulo até a primeira alteração do registro. Os nomes e a regra são os mesmos do `TimestampMixin` adotado nas demais tabelas.

---

## Estrutura Relacional
A estrutura física do banco de dados é composta pelas seguintes tabelas:

### Quadro
| Campo | Restrição |
| :--- | :--- |
| `id` | PK |
| `agenda_id` | FK, NN, UN (composta com `ordem`) |
| `ordem` | NN, UN (composta com `agenda_id`) |
| `titulo` | NN |
| `descricao` | - |
| `cor` | - |
| `imagem_capa` | - |
| `data_criacao` | NN, DEFAULT agora |
| `data_atualizacao` | - (nulo até a primeira alteração) |

### Tarefa
| Campo | Restrição |
| :--- | :--- |
| `id` | PK |
| `quadro_id` | FK, NN |
| `ordem` | NN |
| `titulo` | NN |
| `descricao` | - |
| `cor` | - |
| `imagem_capa` | - |
| `prioridade` | ENUM, NN |
| `concluida` | BOOLEAN, NN |
| `data_limite` | NN |
| `data_criacao` | NN, DEFAULT agora |
| `data_atualizacao` | - (nulo até a primeira alteração) |

---
## Diagramas de Quadro e Tarefa

### Diagrama de Entidades e Relacionamentos
<img src="../assets/DER_quadro_e_tarefa.png"
     width="50%"
     alt="Modelagem conceitual das entidades Quadro e Tarefa."/>

### Esquema Relacional
<img src="../assets/ER_quadro_e_tarefa.png"
     width="50%"
     alt="Modelagem Relacional das entidades Quadro e Tarefa (Mais aproximada da realidade)."/>

---
## Normalização

### Primeira Forma Normal
A modelagem atende aos critérios da primeira forma normal, pois todos os atributos foram modelados para receber apenas valores atômicos, pois não foi reconhecido, para os atributos envolvidos, a necessidade de manter valores multivalorados. A modelagem também evitou a criação de grupos de atributos repetidos. Por fim, cada tupla é identificada individualmente por sua chave primária. Tendo em vista estes fatos, a modelagem corrobora para o cumprimento da primeira forma normal.

Obs: Foi cogitado que a presença do atributo `cor` em Quadro e em Tarefa levasse a Tarefa a possuir mais de uma cor, uma referenciando o Quadro e outra a própria Tarefa, o que geraria um atributo multivalorado. Concluiu-se que isso não ocorre: por herdarem os atributos de Banner, `cor` é replicado como atributo próprio e independente em cada tabela (assim como em Agenda), e a Tarefa não herda nem referencia a cor do Quadro. Cada tabela armazena um único valor atômico de `cor` por registro.

### Segunda Forma Normal
As entidades referidas também atendem aos critérios da segunda forma normal em sua modelagem, pois utilizam uma chave primária simples, no caso `id`, que reforça o cumprimento da norma pelo fato de todos os atributos dependerem da chave primária completamente. Esta decisão de modelagem, de ter uma chave primária simples, foi considerada por reconhecer que a complexidade das entidades não necessita de uma chave primária composta. Dessa forma, foi evitada a dependência parcial de chave candidata para os atributos envolvidos, o que vai ao encontro do objetivo da segunda forma normal.

Foi considerado que a restrição `UNIQUE (agenda_id, ordem)` pode ser tida como uma chave candidata composta, mas não altera essa conclusão de que nenhum atributo não chave depende apenas de parte dela.

### Terceira Forma Normal
A modelagem também atende aos critérios da terceira forma por armazenar os atributos de suas entidades somente em suas tabelas específicas, não repetindo informações que não sejam a chave primária das entidades relacionadas, de forma a evitar a dependência transitiva.

---

## Consulta em Linguagem Natural

### Consultas Simples

- Liste os Quadros dessa agenda específica, na ordem definida.
- Liste as tarefas não concluídas com prioridade `Alta` ou `Crítica`.

### Consultas por Prazo

- Liste as tarefas não concluídas que vencem em 7 dias.
- Liste as tarefas não concluídas com data limite anterior a hoje.
- Liste as tarefas concluídas com data de criação posterior a 31/03/2017.

### Junções
- Listar todas as tarefas de uma agenda, informando o título do quadro de cada uma.
- Listar os quadros que não possuem nenhuma tarefa.

### Agregações
- Contar as tarefas pendentes de uma agenda por nível de prioridade.
- Calcular o percentual de tarefas concluídas em cada quadro que possua tarefas.

---