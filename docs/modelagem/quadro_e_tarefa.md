# Modelagem do Domínio de Quadro e Tarefa
 
## 1. Descrição Geral
 
Este grupo representa o núcleo funcional da agenda pessoal, estruturado hierarquicamente conforme o cliente organiza seus contextos, fluxos de trabalho e atividades individuais.
 
A modelagem utiliza a classe `Banner`, definida como um *Abstract*, para compartilhar atributos comuns entre as classes concretas `Quadro` e `Tarefa`, evitando duplicação de propriedades. Para complementar, também é utilizada a classe `TimestampMixin` para a implementação de atributos de rastreabilidades nas classes de domínio referidas.
 
## 2. Classes a serem Modeladas
 
- **Quadro (Banner, TimestampMixin):** classe concreta que herda os atributos da classe abstrata `Banner` e representa uma lista ou coluna de organização dentro de uma agenda.
- **Tarefa (Banner, TimestampMixin):** classe concreta que herda os atributos de `Banner` e representa uma unidade individual de atividade.
- **Prioridade (Enumeração):** define os níveis de urgência que podem ser atribuídos a uma tarefa.
 
## 3. Pontos Considerados na Modelagem de Atributos e Identificação
 
### 3.1. Banner
 
Classe definida como *Abstract*, responsável por disponibilizar estes atributos de identificação e customização:
 
- `titulo`: título do elemento.
- `descricao`: descrição do elemento.
- `cor`: identificação visual por cor.
- `imagem_capa`: imagem para customização do elemento.

Nesta modelagem, `Quadro` e `Tarefa` possuem estes atributos, embora não estejam presentes em seus quadros, pois são atributos herdados. 

Isto é fruto de uma decisão tomada para fins de organização, em que se houvesse atributos herdados, estes ficariam representados apenas nas modelagem do UML das classes "pai", não se repetindo nas classes herdeiras para não dar a entender uma repetição de atributos. 

Neste caso, reforço que estes atributos de identificação e customização estão presentens no UML de `Agenda`e `Banner`.

### 3.2. TimestampMixin

Classe *Mixin*, responsável por disponibilizar atributos de rastreabilidade que são utilizados por diversas classes, incluindo `Quadro` e `Tarefa`:
 
- `data_criacao`: registra a criação de um objeto, reforçando a unicidade do mesmo.
- `data_atualizacao`: registra as atualizações feitas no objeto, para fins de rastreabilidade.

### 3.3. Quadro
 
Classe concreta que herda de `Banner` e `TimestampMixin`, acrescentando atributos e operações específicos para organização das tarefas:

- `id`: identificador único de quadro.
- `ordem`: posição de ordenação do quadro.

 
Operações:
- `listar_tarefas() : list<Tarefa>`: retorna a lista de tarefas associadas ao quadro.
- `adicionar_tarefa(tarefa) : None`: adiciona uma tarefa ao quadro.
- `remover_tarefa(tarefa) : None`: remove uma tarefa do quadro.
- `reordenar(nova_ordem) : None`: atualiza a posição do quadro.
 
### 3.4. Tarefa
 
Classe concreta que herda de `Banner` e `TimestampMixin`, representando uma atividade individual dentro de um quadro.
 
Atributos específicos:

- `id`: identificador único para tarefa.
- `data_limite`: prazo estabelecido para conclusão da tarefa.
- `concluida`: indicador booleano do estado de conclusão.
- `ordem`: posição de ordenação da tarefa dentro do quadro.
- `prioridade`: nível de urgência, definido pela enumeração `Prioridade`.

 
Operações:
- `concluir() : None`: registra a conclusão da tarefa.
- `reabrir() : None`: altera o estado da tarefa para não concluída.
- `mover_para(quadro) : None`: transfere a tarefa para outro quadro.
- `esta_vencida() : bool`: verifica se o prazo da tarefa expirou.
 
### 3.5. Prioridade
 
Enumeração responsável por representar os níveis de urgência de uma tarefa, contendo os seguintes valores:
 
- `BAIXA`
- `MEDIA`
- `ALTA`
- `CRITICA`
 
A tarefa possui uma prioridade atribuída por meio de uma associação direcionada à enumeração.
 
## 4. Relações e Regras de Negócio
 
### 4.1. Agenda e Quadro
 
- Uma `Agenda` possui obrigatoriamente **um ou mais Quadros** (`1..*`).
- Cada `Quadro` pertence a exatamente **uma Agenda** (`1`).
- A relação é de **composição**, indicando que os quadros integram a estrutura da agenda.
 
### 4.2. Quadro e Tarefa
 
- Um `Quadro` pode conter **zero ou várias Tarefas** (`0..*`).
- Cada `Tarefa` pertence a exatamente **um Quadro** (`1`).
- A relação é de **composição**, indicando que as tarefas integram a estrutura organizacional do quadro.
 
### 4.3. Tarefa e Prioridade
 
- Cada `Tarefa` possui uma prioridade definida pela enumeração `Prioridade`.
- A associação é direcionada de `Tarefa` para `Prioridade`, representando a atribuição do nível de urgência.
 
### 4.4. Tarefa, AlertaNormal e Lembrete
 
- Uma `Tarefa` pode possuir **no máximo um AlertaNormal** (`0..1`) e **no máximo um Lembrete** (`0..1`).
- Cada `AlertaNormal` e cada `Lembrete` pertence a exatamente **uma Tarefa** (`1`).
- Ambas as relações são de **composição**: o alerta normal e o lembrete integram a tarefa e não existem sem ela, sendo removidos junto com a tarefa.
- Os alertas são gerados pelo sistema quando o prazo da tarefa expira ou quando são atingidos determinados marcos de tempo.

## 5. Diagrama UML

```mermaid
classDiagram

      class Banner {
    <<abstract>>
    }

    class TimestampMixin {
    <<mixin>>
    #data_criacao: datetime
    #data_atualizacao: datetime
    }

    class Quadro {
        -id: int
        -ordem: int
        +listar_tarefas() list~Tarefa~
        +adicionar_tarefa(tarefa: Tarefa) None
        +remover_tarefa(tarefa: Tarefa) None
        +reordenar(nova_ordem: int) None
    }

    class Tarefa {
        -id: int
        -data_limite: datetime
        -concluida: bool
        -ordem: int
        -prioridade: Prioridade
        +concluir() None
        +reabrir() None
        +mover_para(quadro: Quadro) None
        +esta_vencida() bool
    }

    class Prioridade {
        <<enumeration>>
        BAIXA
        MEDIA
        ALTA
        CRITICA
    }

    Banner <|-- Quadro
    Banner <|-- Tarefa

    TimestampMixin <|-- Quadro
    TimestampMixin <|-- Tarefa
 
    Agenda "1" *-- "1..*" Quadro : organiza
    Quadro "1" *-- "0..*" Tarefa : contém
    Tarefa --> Prioridade : tem
    Tarefa "1" *-- "0..1" AlertaNormal : possui
    Tarefa "1" *-- "0..1" Lembrete : possui
```