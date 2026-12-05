# Modelagem do Domínio de Quadro e Tarefa

## 1. Descrição Geral

Este grupo representa o núcleo funcional da agenda pessoal, estruturado hierarquicamente conforme o cliente organiza seus contextos, fluxos de trabalho e atividades individuais.

A modelagem utiliza a classe `Banner`, definida como um *Mixin*, para compartilhar atributos comuns entre as classes concretas `Quadro` e `Tarefa`, evitando duplicação de propriedades.

## 2. Classes a serem Modeladas

- **Banner (Mixin):** estrutura compartilhada que fornece os atributos básicos de identificação e apresentação.
- **Quadro (Banner):** classe concreta que herda os atributos de `Banner` e representa uma lista ou coluna de organização dentro de uma agenda.
- **Tarefa (Banner):** classe concreta que herda os atributos de `Banner` e representa uma unidade individual de atividade.
- **Prioridade (Enumeração):** define os níveis de urgência que podem ser atribuídos a uma tarefa.

## 3. Pontos Considerados na Modelagem de Atributos e Identificação

### 3.1. Banner

Classe definida como *Mixin*, responsável por disponibilizar atributos compartilhados entre `Quadro` e `Tarefa`:

- `id`: identificador único.
- `titulo`: título do elemento.
- `descricao`: descrição do elemento.
- `cor`: identificação visual por cor.

### 3.2. Quadro

Classe concreta que herda de `Banner`, acrescentando atributos e operações específicos para organização das tarefas:

- `ordem`: posição de ordenação do quadro.
- `data_criacao`: timestamp de criação.
- `data_atualizacao`: timestamp da última atualização.

Operações:
- `listar_tarefas()`: retorna a lista de tarefas associadas ao quadro.
- `adicionar_tarefa(tarefa)`: adiciona uma tarefa ao quadro.
- `remover_tarefa(tarefa)`: remove uma tarefa do quadro.
- `reordenar(nova_ordem)`: atualiza a posição do quadro.

### 3.3. Tarefa

Classe concreta que herda de `Banner`, representando uma atividade individual dentro de um quadro.

Atributos específicos:

- `data_limite`: prazo estabelecido para conclusão da tarefa.
- `concluida`: indicador booleano do estado de conclusão.
- `ordem`: posição de ordenação da tarefa dentro do quadro.
- `prioridade`: nível de urgência, definido pela enumeração `Prioridade`.
- `data_criacao`: timestamp de criação.
- `data_atualizacao`: timestamp da última atualização.

Operações:
- `concluir()`: registra a conclusão da tarefa.
- `reabrir()`: altera o estado da tarefa para não concluída.
- `mover_para(quadro)`: transfere a tarefa para outro quadro.
- `esta_vencida()`: verifica se o prazo da tarefa expirou.

### 3.4. Prioridade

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

### 4.4. Tarefa e Alerta

- Uma `Tarefa` pode gerar **zero ou vários Alertas** (`0..*`).
- Cada `Alerta` está associado a exatamente **uma Tarefa** (`1`).
- Os alertas são gerados pelo sistema quando o prazo da tarefa expira ou quando são atingidos determinados marcos de tempo.

## 5. Diagrama UML

```mermaid
classDiagram

    class Banner {
        <<Mixin>>
        #id: int
        #titulo: str
        #descricao: str
        #cor: str
    }

    class Quadro {
        -ordem: int
        -data_criacao: datetime
        -data_atualizacao: datetime
        +listar_tarefas() list~Tarefa~
        +adicionar_tarefa(tarefa: Tarefa)
        +remover_tarefa(tarefa: Tarefa)
        +reordenar(nova_ordem: int)
    }

    class Tarefa {
        -data_limite: datetime
        -concluida: bool
        -ordem: int
        -prioridade: Prioridade
        -data_criacao: datetime
        -data_atualizacao: datetime
        +concluir()
        +reabrir()
        +mover_para(quadro: Quadro)
        +esta_vencida()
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
git pull origin develop --no-rebase

    Agenda "1" *-- "1..*" Quadro : possui
    Quadro "1" *-- "0..*" Tarefa : contém
    Tarefa --> Prioridade : tem
    Tarefa "1" --> "0..*" Alerta : gera
```