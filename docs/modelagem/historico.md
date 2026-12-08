# 🕘 Modelagem UML do domínio de Histórico:

<br>

## Descrição Geral
O Domínio de Histórico representa o registro de eventos associados aos atores da plataforma (`Cliente` e `Admin`). É estruturado por meio de herança: cada ator possui um histórico próprio, que agrupa uma coleção de logs imutáveis (append-only).

<br>

## Classes de domínio:
- **Historico**(ABC): classe abstrata base dos históricos;
- **HCliente**(Historico): classe concreta que herda de Historico, histórico de um `Cliente`;
- **HAdmin**(Historico): classe concreta que herda de Historico, histórico de um `Admin`;
- **Log**(ABC): classe abstrata base dos registros;
- **LogCliente**(Log): classe concreta que herda de Log, registro de um evento de `Cliente`;
- **LogAdmin**(Log): classe concreta que herda de Log, registro de um evento de `Admin`;

> Os atributos de `Log`, `LogCliente` e `LogAdmin` foram omitidos nesta modelagem.

<br>

## Relações e Regras de Negócio

### Historico:
Responsável por agrupar os atributos e comportamentos comuns aos históricos.
- Classe abstrata, especializada por `HCliente` e `HAdmin`.
- Não possui tabela própria: seus atributos comuns (`id`, `criado_em`, `ultima_edicao`) são replicados nas tabelas das classes concretas.
- Identificado por  int`.

### HCliente:
Histórico de um `Cliente`, agrupando os logs de suas ações no sistema.
- Um `Cliente` possui um único `HCliente` e um `HCliente` está relacionado a um único `Cliente`.
- Relação de composição com `Cliente`: a exclusão de um `Cliente` remove em cascata seu `HCliente` (`ON DELETE CASCADE`).
- Um `HCliente` agrupa 0 ou N `LogCliente`, mas um `LogCliente` pertence a um único `HCliente`.
- A exclusão de um `HCliente` remove em cascata seus `LogCliente` (`ON DELETE CASCADE`).

### HAdmin:
Histórico de um `Admin`, agrupando os logs de auditoria de suas ações administrativas.
- Um `Admin` possui um único `HAdmin`, mas um `HAdmin` está relacionado a 0 ou 1 `Admin` (0 quando o `Admin` foi removido).
- Relação de agregação com `Admin`: o histórico é persistido mesmo depois que o `Admin` foi removido (`ON DELETE SET NULL`).
- Possui o atributo `adminExiste` (default `true`). `admin_id` nulo e `adminExiste = false` indicam `Admin` removido.
- Apenas `Admins` com nível de acesso **ANALISTA** ou superior podem consultar `HAdmin`.
- Um `HAdmin` agrupa 0 ou N `LogAdmin`, mas um `LogAdmin` pertence a um único `HAdmin`.
- Logs nunca são removidos em cascata (`ON DELETE RESTRICT`).

### Log (LogCliente / LogAdmin):
Registros individuais de eventos, vinculados ao seu respectivo histórico.
- Classes abstrata (`Log`) e concretas (`LogCliente`, `LogAdmin`).
- Logs são imutáveis (append-only): só podem ser criados e consultados, nunca alterados.
- Não existe tabela para `Log`: cada classe concreta possui sua própria tabela.

<br>

## Modelagem UML:
```mermaid
classDiagram
    class Historico {
        <<abstract>>
        -id: int
        -criadoEm: Datetime
        -ultimaEdicao: Datetime
        +getId() int
    }

    class HCliente {
        -logs: LogCliente[0..*]
        +addLog(LogCliente) void
        +getLogs() LogCliente[]
        +getClientHistory() LogCliente[]
    }

    class HAdmin {
        -adminExiste: boolean
        -logs: LogAdmin[0..*]
        +addLog(LogAdmin) void
        +getLogs() LogAdmin[]
        +getAdminHistory() LogAdmin[]
    }

    class Log {
        <<abstract>>
    }

    class LogCliente
    class LogAdmin
    class Cliente
    class Admin

    Historico <|-- HCliente : Herança (é um)
    Historico <|-- HAdmin : Herança (é um)
    Log <|-- LogCliente : Herança (é um)
    Log <|-- LogAdmin : Herança (é um)
    Cliente "1" *-- "1" HCliente : possui (composição)
    Admin "1" o-- "0..1" HAdmin : possui (agregação)
    HCliente "1" *-- "0..*" LogCliente : contém (composição)
    HAdmin "1" *-- "0..*" LogAdmin : registra (composição)
```
