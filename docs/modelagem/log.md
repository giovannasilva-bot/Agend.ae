# 🧾 Modelagem UML do Domínio de Log

## Descrição Geral

O Domínio de Log representa a camada de auditoria e rastreabilidade da plataforma Agend.ae. Sua modelagem conceitual utiliza herança para diferenciar eventos operacionais realizados por clientes e eventos administrativos, integrando os registros aos históricos `HCliente` e `HAdmin` e ao mecanismo de permissões.

A classe `Log` é abstrata e reúne os atributos comuns aos registros de auditoria. As classes concretas `LogCliente` e `LogAdmin` especializam essa estrutura.

**Distinção entre UML e banco de dados:** a classe abstrata `Log` existe no modelo orientado a objetos, mas não corresponde a uma tabela física no esquema relacional. No banco de dados, os atributos comuns são incorporados diretamente às tabelas concretas `LogCliente` e `LogAdmin`.

## Classes de Domínio

- **Log (ABC):** classe abstrata base para todos os registros de eventos.
- **LogCliente (Log):** classe concreta voltada ao rastreamento das ações realizadas pelos clientes.
- **LogAdmin (Log):** classe concreta voltada à auditoria das ações administrativas.
- **HCliente:** classe do domínio de Histórico responsável por agrupar os registros `LogCliente` de um cliente.
- **HAdmin:** classe do domínio de Histórico responsável por agrupar os registros `LogAdmin` de um administrador.

## Relações e Regras de Negócio

### Log

Responsável por reunir os atributos e comportamentos comuns a todos os registros de auditoria.

- É uma classe abstrata, especializada por `LogCliente` e `LogAdmin`.
- A especialização é total e disjunta: todo registro pertence a exatamente um dos subtipos, sem registros genéricos ou pertencentes simultaneamente aos dois.
- Todos os registros são imutáveis após a criação, não permitindo edição manual pela plataforma.
- O atributo `data_hora` é gerado automaticamente no padrão UTC no momento da persistência.
- Registra operações concluídas com sucesso e falhas relevantes para auditoria por meio do atributo `status_sucesso`.
- Possui os atributos `id`, `data_hora`, `acao`, `descricao`, `ip_origem`, `status_sucesso` e `severidade`.
- Não armazena o e-mail do responsável pelo evento. A identificação utiliza os identificadores próprios das entidades, evitando manter no log um dado de contato que pode ser alterado posteriormente.
- No mapeamento relacional, não é criada uma tabela física para `Log`; seus atributos comuns são incorporados às tabelas dos subtipos concretos.

### LogCliente

Representa os registros de auditoria referentes às ações realizadas pelos clientes na plataforma.

- Herda os atributos comuns da classe abstrata `Log`.
- Um `LogCliente` está relacionado a exatamente um `HCliente`, enquanto um `HCliente` pode possuir de zero a vários registros de `LogCliente`.
- Armazena `entidade_afetada` e `entidade_id`, permitindo identificar qual recurso foi modificado.
- O vínculo com `HCliente` é implementado no esquema relacional pela chave estrangeira `h_cliente_id`; esse campo representa o relacionamento e não é atributo próprio da classe no modelo conceitual.
- A exclusão de um `Cliente` remove em cascata seu `HCliente` e, consequentemente, os registros de `LogCliente` associados, conforme a regra de integração entre os domínios.
- O `HCliente` possui os atributos `id`, `cliente_id` e `data_criacao`.
- `HCliente.cliente_id` é uma referência externa ao Domínio de Usuário, obrigatória e única, garantindo um único histórico por cliente.

### LogAdmin

Representa os registros de auditoria referentes às ações realizadas pelos administradores.

- Herda os atributos comuns da classe abstrata `Log`.
- Um `LogAdmin` está relacionado a exatamente um `HAdmin`, enquanto um `HAdmin` pode possuir de zero a vários registros de `LogAdmin`.
- Armazena `id_admin`, `nivel_acesso_nome`, `permissao_chave` e `alvo_id`, permitindo identificar o administrador responsável, seu nível de acesso, a permissão utilizada e o alvo da ação.
- O vínculo com `HAdmin` é implementado no esquema relacional pela chave estrangeira `h_admin_id`; esse campo representa o relacionamento e não é atributo próprio da classe no modelo conceitual.
- Os registros de `LogAdmin` não são removidos em cascata. Permanecem armazenados no histórico mesmo após a inativação ou remoção do administrador responsável.
- O `HAdmin` possui os atributos `id`, `admin_id` e `data_criacao`.
- `HAdmin.admin_id` é uma referência externa ao Domínio de Usuário, única e anulável. Após a remoção do administrador, recebe `NULL`, preservando o histórico.
- `LogAdmin.id_admin` mantém a identificação do administrador responsável por cada evento e não deve ser confundido com `HAdmin.admin_id`. O identificador permanece no registro de auditoria mesmo após a remoção do administrador.
- Apenas administradores com nível `ANALISTA` ou `MASTER` têm permissão para consultar registros de `LogAdmin` de outros administradores.

### HCliente e HAdmin: atributos derivados

- **`HCliente.ultima_edicao`:** atributo derivado, obtido a partir da data e hora do registro mais recente em `LogCliente`. Não é armazenado como coluna.
- **`HAdmin.ultima_edicao`:** atributo derivado, obtido a partir da data e hora do registro mais recente em `LogAdmin`. Não é armazenado como coluna.
- **`HAdmin.admin_existe`:** atributo derivado que indica se o administrador ainda existe. É verdadeiro enquanto `admin_id` possuir valor e falso quando `admin_id` for nulo. Não é armazenado como coluna.

## Modelagem UML

```mermaid
classDiagram
    class Log {
        <<abstract>>
        -id
        -data_hora
        -acao
        -descricao
        -ip_origem
        -status_sucesso
        -severidade
    }

    class LogCliente {
        -entidade_afetada
        -entidade_id
    }

    class LogAdmin {
        -id_admin
        -nivel_acesso_nome
        -permissao_chave
        -alvo_id
    }

    class HCliente {
        +id
        +cliente_id
        +data_criacao
        +ultima_edicao*
    }

    class HAdmin {
        +id
        +admin_id
        +data_criacao
        +ultima_edicao*
        +admin_existe*
    }

    Log <|-- LogCliente : Herança
    Log <|-- LogAdmin : Herança

    HCliente "1" o-- "0..*" LogCliente : registra
    HAdmin "1" o-- "0..*" LogAdmin : registra
```

`*` indica atributo derivado, calculado e não armazenado como coluna. Os identificadores `cliente_id`, `admin_id` e `LogAdmin.id_admin` são referências ao Domínio de Usuário; como o Domínio de Log é representado separadamente, as classes `Cliente` e `Admin` não aparecem neste diagrama.

## Implementação da Captura e Persistência de Logs

A geração de registros de `LogAdmin` integra-se diretamente aos decorators de validação de acesso do domínio de Usuário, automatizando a auditoria sem acoplar a lógica de log às regras de negócio.

### `@log_register(acao, severidade)` — Auditoria Pós-Execução

- Executa a função da rota protegida por meio de `await func(*args, **kwargs)`.
- Captura automaticamente o `ip_origem` por meio de `request.client.host` e o `alvo_id` pelos parâmetros da requisição.
- Lê `id_admin`, `nivel_acesso_nome` e `permissao_chave` diretamente de `request.state`, informações disponibilizadas previamente por `@auth_token` e `@require_permission`.
- Persiste o registro de `LogAdmin` vinculado ao `HAdmin` correspondente.
- Quando a operação é concluída com sucesso, registra `status_sucesso = True`.
- Em caso de exceção, grava o evento com `status_sucesso = False` e severidade `AVISO` antes de propagar o erro.
- O decorator não deve armazenar e-mail no registro. A identificação do administrador é feita por `id_admin`.
- A captura da exceção deve permitir que o registro de falha seja persistido antes que o erro seja propagado novamente.

### Fluxo sugerido para os decorators

```python
@router.put("/admin/permissoes/{id}")
@auth_token
@require_permission("admin.permissoes.editar")
@log_register(acao="ALTERAR_PERMISSAO", severidade="ALERTA")
async def alterar_permissao(request: Request, id: int):
    ...
```

```python
@router.put("/admin/bloquear/{id}")
@auth_token
@require_permission("admin.bloquear")
@log_register(acao="BLOQUEAR_USUARIO", severidade="CRITICO")
async def bloquear_usuario(request: Request, id: int):
    ...
```

## Fluxo de Execução do Decorator

1. **Autenticação — `@auth_token`:** valida o token e disponibiliza a identificação do administrador em `request.state`.
2. **Autorização — `@require_permission`:** verifica se o administrador está ativo e se possui a permissão necessária para executar a operação.
3. **Execução — rota:** a função solicitada é executada.
4. **Auditoria — `@log_register`:**
   - Se a operação for concluída, registra o evento com `status_sucesso = True`.
   - Se ocorrer uma exceção, registra o evento com `status_sucesso = False` e severidade `AVISO`, e depois propaga a exceção.
5. **Persistência:** o registro é armazenado no `HAdmin` correspondente, preservando a rastreabilidade da ação.

A ordem dos decorators no exemplo faz com que a autenticação e a autorização sejam executadas antes da auditoria da operação protegida. O decorator de log envolve a execução da rota, permitindo registrar o resultado da operação.

## Resumo dos Relacionamentos

| Relacionamento | Cardinalidade | Significado |
|---|---|---|
| `Log` → `LogCliente` | Herança | `LogCliente` especializa a classe abstrata `Log`. |
| `Log` → `LogAdmin` | Herança | `LogAdmin` especializa a classe abstrata `Log`. |
| `HCliente` → `LogCliente` | `1` para `0..*` | Um histórico de cliente pode registrar nenhum ou vários logs; cada log pertence a um único histórico. |
| `HAdmin` → `LogAdmin` | `1` para `0..*` | Um histórico de administrador pode registrar nenhum ou vários logs; cada log pertence a um único histórico. |

## Observações da Modelagem

- A classe abstrata `Log` concentra os dados comuns e evita a repetição conceitual de atributos nas especializações.
- A existência da classe `Log` no modelo UML não implica a criação de uma tabela física correspondente. No esquema relacional, os atributos comuns são incorporados em `LogCliente` e `LogAdmin`.
- A separação entre `LogCliente` e `LogAdmin` permite distinguir auditoria de uso da plataforma e auditoria administrativa.
- Os registros são imutáveis para preservar a confiabilidade da auditoria.
- O histórico do cliente segue a regra de exclusão em cascata descrita para `Cliente` e `HCliente`.
- O histórico administrativo deve ser preservado mesmo após a remoção do administrador. Nesse caso, `HAdmin.admin_id` recebe `NULL`, mas `LogAdmin.id_admin` permanece armazenado para identificar a autoria histórica.
- `HCliente.cliente_id` e `HAdmin.admin_id` são referências externas únicas; o primeiro é obrigatório e o segundo pode ser nulo após a remoção do administrador.
- A consulta aos logs administrativos de outros administradores é restrita aos níveis `ANALISTA` e `MASTER`.
