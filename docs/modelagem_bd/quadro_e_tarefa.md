# Modelagem do Banco de Dados do domínio de Quadro e Tarefa

## Descrição Geral
O domínio de **Quadro** e **Tarefa** representa a estrutura responsável pela organização das atividades dentro de uma **Agenda**. A modelagem permite que cada cliente organize suas atividades por meio de Quadros, que agrupam e ordenam as Tarefas conforme a necessidade.

A estrutura é composta por duas entidades principais, **Quadro** e **Tarefa**, que possuem atributos próprios e relacionamentos de dependência entre si.

---

## Entidades do Banco de Dados

### Quadro
Representa uma estrutura de organização pertencente a uma Agenda, responsável por agrupar e organizar um conjunto de Tarefas.

**Atributos:**
- `id`: chave primária, responsável pela identificação única do quadro.
- `agenda_id`: chave estrangeira que referencia a Agenda à qual o quadro pertence.
- `ordem`: posição de ordenação do quadro dentro da Agenda, com restrição de unicidade.
- `titulo`: título do quadro.
- `data_criacao`: timestamp de criação do registro.
- `data_atualizacao`: timestamp da última atualização do registro.

### Tarefa
Representa uma atividade individual pertencente a um Quadro, permitindo registrar informações, acompanhar seu estado de conclusão e controlar seus prazos.

**Atributos:**
- `id`: chave primária, responsável pela identificação única da tarefa.
- `quadro_id`: chave estrangeira que referencia o Quadro ao qual a tarefa pertence.
- `ordem`: posição de ordenação da tarefa dentro do quadro.
- `titulo`: título da tarefa.
- `descricao`: descrição da tarefa.
- `cor`: identificação visual da tarefa.
- `prioridade`: nível de urgência atribuído à tarefa.
- `concluida`: indicador booleano que representa o estado de conclusão da tarefa.
- `data_limite`: data e horário estabelecidos para a conclusão da tarefa.
- `data_criacao`: timestamp de criação do registro.
- `data_atualizacao`: timestamp da última atualização do registro.

#### Prioridade
A prioridade representa os níveis de urgência disponíveis para classificação das tarefas. Ela, por si só, não constitui uma entidade, mas é um atributo com comportamento particular devido a sua origem em progamação orientadas a objetos.

Os valores definidos para ela são:
- `BAIXA`
- `MEDIA`
- `ALTA`
- `CRITICA`

Esse atributo pode ser armazenado diretamente na tabela **Tarefa**, utilizando os valores definidos pela enumeração, sem a necessidade de uma tabela independente para sua representação.

---

## Relacionamentos e Regras de Integridade

### Agenda e Quadro
- Uma Agenda possui obrigatoriamente um ou mais Quadros (`1:N`).
- Cada Quadro pertence a exatamente uma Agenda (`N:1`).
- A tabela **Quadro** possui a coluna `agenda_id` como chave estrangeira, referenciando a tabela **Agenda**.
- A exclusão de uma Agenda implica a exclusão de seus respectivos Quadros, por meio de exclusão em cascata.

### Quadro e Tarefa
- Um Quadro pode possuir zero ou várias Tarefas (`1:N`).
- Cada Tarefa pertence obrigatoriamente a exatamente um Quadro (`N:1`).
- A tabela **Tarefa** possui a coluna `quadro_id` como chave estrangeira, referenciando a tabela **Quadro**.
- A exclusão de um Quadro implica a exclusão de suas respectivas Tarefas, por meio de exclusão em cascata.
- A ordenação das tarefas é independente para cada quadro.

### Restrições de Integridade
- Os campos `id` das duas entidades são definidos como chaves primárias (`PK`).
- Os campos `agenda_id` e `quadro_id` são definidos como chaves estrangeiras (`FK`).
- O atributo `ordem` da tabela **Quadro** possui restrição de unicidade (`UN`), garantindo que não existam quadros com a mesma posição dentro da mesma agenda, conforme a regra de ordenação pretendida.
- O atributo `prioridade` deve aceitar somente os valores definidos para a enumeração **Prioridade**.
- O atributo `concluida` deve armazenar valores booleanos.
- Os atributos `data_criacao` e `data_atualizacao` devem armazenar informações temporais para controle dos registros.

---

## Estrutura Relacional
A estrutura física do banco de dados é composta pelas seguintes tabelas:

### Quadro
| Campo | Restrição |
| :--- | :--- |
| `id` | PK |
| `agenda_id` | FK |
| `ordem` | UN |
| `titulo` | - |
| `descricao` | - |
| `data_criacao` | - |
| `data_atualizacao` | - |

### Tarefa
| Campo | Restrição |
| :--- | :--- |
| `id` | PK |
| `quadro_id` | FK |
| `ordem` | - |
| `titulo` | - |
| `descricao` | - |
| `cor` | - |
| `prioridade` | ENUM |
| `concluida` | BOOLEAN |
| `data_limite` | - |
| `data_criacao` | - |
| `data_atualizacao` | - |

---
## Diagramas de Quadro e Tarefa

### Diagrama de Entidades e Relacionamentos
<img src="/workspaces/Agend.ae/docs/assets/DER_quadro_e_tarefa.png"
     width="50%"
     alt="Modelagem conceitual das entidades Quado e Tarefa."/>

### Esquema Relacional
<img src="/workspaces/Agend.ae/docs/assets/ER_quadro_e_tarefa.png"
     width="50%"
     alt="Modelagem Relacional das entidades Quado e Tarefa (Mais aproximada da realidade)."/>

---
## Normalização

### Primeira Forma Normal
A modelagem atende aos critérios da primeira forma normal, pois todos os atributos foram modelados para receber apenas valores atômicos, pois não foi reconhecido, para os atributos envolvidos, a necessidade de manter valores multivalorados. A modelagem também evitou a criação de grupos de atributos repetidos. Por fim, cada tupla é identificada individualmente por sua chave primária. Tendo em vista estes fatos, a modelagem corrobora para o cumprimento da primeira forma normal.

Obs: Foi cogitado que Quadro possuisse o atributo cor, o que poderia levar a Tarefa possuir mais de uma cor. Uma referenciando o Quadro e outra a própria Tarefa, o que geraria um atributo multivalorado. Após refletir sobre essa possibilidade, foi brevemente concluído que essa ideia foje da complexidade esperada e o atributo cor foi mantida como valor atômico exclusivo de tarefa.

### Segunda Forma Normal
As entidades referidas também atendem aos critérios da segunda forma normal em sua modelagem, pois utilizam uma chave primária simples, no caso `ID`, que reforça o cumprimento da norma pelo fato de todos os atributos dependerem da chave primária completamente. Esta decisão de modelagem, de ter uma chave primária simples, foi considerada por reconhecer que a complexidade das entidades não necessitam de uma chave primária composta. Dessa forma, foi evitado a dependência parcial de chave candidata para os atribtutos envolvidos, o que vai de encontro com o objetivo da segunda forma normal.

### Terceira Forma Normal
A modelagem também atende aos critérios da terceira forma por armazenar os atributos de suas entidades somente em suas tabelas específicas, não repetindo informações que não seja a chave primária das entidades relaciondas, de forma a evitar a dependência transitiva.

---

## Consulta em Linguagem Natural

### Consultas Simples

- Liste os Quadros dessa agenda específca, na ordem definida.
- Lista as tarefas não concluídas com prioridade `Alta`ou `Crítica`.

### Consultas por Prazo

- Liste as tarefas não concluídas que se vencem em 7 dias.
- Liste as tarefas não concluídas com data inferior a hoje.
- Liste as tarefas concluídas com de criação superior a 31/03/2017

### Junções
- Listar todas as tarefas de uma agenda, informando o título do quadro de cada uma.
- Listar os quadros que não possuem nenhuma tarefa.

### Agregações
- Contar as tarefas pendentes de uma agenda por nível de prioridade.
- Calcular o percentual de tarefas concluídas em cada quadro que possua tarefas.

---