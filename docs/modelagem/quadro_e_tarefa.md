
---
<h1 align="center">Diagrama UML</h1>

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

    Agenda "1" *-- "0..*" Quadro : possui
    Quadro "1" *-- "0..*" Tarefa : contém
    Tarefa --> Prioridade : tem
    Tarefa "1" --> "0..*" Alerta : gera
    ```