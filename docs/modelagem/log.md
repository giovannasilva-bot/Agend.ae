# 🧾 Modelagem UML do domínio de Log:

<br>

## Descrição Geral

O Domínio de Log representa a camada de auditoria e rastreabilidade da plataforma, estruturado por meio de herança para diferenciar eventos operacionais de clientes e eventos críticos de administração, integrando-se diretamente aos históricos (`HCliente` e `HAdmin`) e ao mecanismo de permissões.

<br>

## Classes de domínio:

- **Log**(ABC): classe abstrata base para todos os registros de eventos;
- **LogCliente**(Log): classe concreta voltada ao rastreamento das ações realizadas pelos clientes;
- **LogAdmin**(Log): classe concreta voltada à auditoria das ações administrativas;
- **HCliente**: classe do domínio de Histórico responsável por armazenar os registros `LogCliente`;
- **HAdmin**: classe do domínio de Histórico responsável por armazenar os registros `LogAdmin`.

<br>

## Relações e Regras de Negócio

### Log:

Responsável por reunir os atributos e comportamentos comuns a todos os registros de auditoria.

- Classe base especializada por `LogCliente` e `LogAdmin`.
- Todos os registros são imutáveis após a criação, não permitindo edição manual pela plataforma.
- O atributo `data_hora` é gerado automaticamente no padrão UTC no momento da persistência.
- Registra operações concluídas com sucesso e falhas relevantes para auditoria por meio do atributo `status_sucesso`.
- Possui os atributos `id`, `data_hora`, `acao`, `descricao`, `ip_origem`, `status_sucesso` e `severidade`.
- Não armazena o e-mail do responsável pelo evento. A identificação deve utilizar os identificadores próprios das entidades, evitando manter no log um dado de contato que pode ser alterado posteriormente.

### LogCliente:

Representa os registros de auditoria referentes às ações realizadas pelos clientes na plataforma.

- Herda os atributos comuns da classe abstrata `Log`.
- Um `LogCliente` está relacionado a exatamente um `HCliente`, enquanto um `HCliente` pode possuir de 0 a N registros de `LogCliente`.
- Armazena `entidade_afetada` e `entidade_id`, permitindo identificar qual recurso foi modificado.
- A exclusão de um `Cliente` remove em cascata seu `HCliente` e, consequentemente, os registros de `LogCliente` associados.
- O `HCliente` possui os atributos `id` e `cliente_id`.

### LogAdmin:

Representa os registros de auditoria referentes às ações realizadas pelos administradores.

- Herda os atributos comuns da classe abstrata `Log`.
- Um `LogAdmin` está relacionado a exatamente um `HAdmin`, enquanto um `HAdmin` pode possuir de 0 a N registros de `LogAdmin`.
- Armazena `id_admin`, `nivel_acesso_nome`, `permissao_chave` e `alvo_id`, permitindo identificar o administrador responsável, seu nível de acesso, a permissão utilizada e o alvo da ação.
- Os registros de `LogAdmin` não são removidos em cascata: permanecem persistidos no `HAdmin` mesmo após a inativação ou remoção do administrador responsável.
- O `HAdmin` possui os atributos `id` e `admin_id`.
- Apenas administradores com nível `ANALISTA` ou `MASTER` têm permissão para consultar registros de `LogAdmin` de outros administradores.

<br>

## Modelagem UML:

```mermaid
classDiagram
    class Log {
        <<abstract>>
        -int id
        -datetime data_hora
        -TipoAcao acao
        -str descricao
        -str ip_origem
        -bool status_sucesso
        -Severidade severidade
    }

    class LogCliente {
        -str entidade_afetada
        -int entidade_id
    }

    class LogAdmin {
        -int id_admin
        -str nivel_acesso_nome
        -str permissao_chave
        -int alvo_id
    }

    class HCliente {
        +int id
        +int cliente_id
    }

    class HAdmin {
        +int id
        +int admin_id
    }

    class TipoAcao {
        <<enumeration>>
        AGENDA_CRIAR
        QUADRO_CRIAR
        TAREFA_CRIAR
        TAREFA_ATUALIZAR
        ADMIN_CRIAR
        CLIENTE_INATIVAR
        ADMIN_SUSPENDER
        HISTORICO_CONSULTAR
    }

    class Severidade {
        <<enumeration>>
        INFO
        AVISO
        ALTA
        CRITICA
    }

    Log <|-- LogCliente : Herança
    Log <|-- LogAdmin : Herança

    HCliente "1" *-- "0..*" LogCliente : registra
    HAdmin "1" *-- "0..*" LogAdmin : registra
```

<br>

## Implementação da Captura e Persistência de Logs

A geração de registros de `LogAdmin` integra-se diretamente aos decorators de validação de acesso do domínio de Usuário, automatizando a auditoria sem acoplar a lógica de log às regras de negócio.

### **@log_register(acao, severidade)** (Auditoria Pós-Execução):

- Executa primeiro a função da rota protegida (`await func(*args, **kwargs)`).
- Captura automaticamente o `ip_origem` por meio de `request.client.host` e o `alvo_id` pelos parâmetros da requisição.
- Lê `id_admin`, `nivel_acesso_nome` e `permissao_chave` diretamente de `request.state`, informações disponibilizadas previamente por `@auth_token` e `@require_permission`.
- Persiste o registro de `LogAdmin` vinculado ao `HAdmin` correspondente.
- Quando a operação é concluída com sucesso, registra `status_sucesso = True`.
- Em caso de exceção, grava o evento com `status_sucesso = False` e `severidade = AVISO` antes de propagar o erro.
- O decorator não deve armazenar e-mail no registro. A identificação do administrador é feita por `id_admin`.

O atributo `severidade` utiliza a enumeração `Severidade`, que padroniza os níveis de classificação dos eventos registrados:

- `INFO`: eventos informativos;
- `AVISO`: situações que exigem atenção;
- `ALTA`: eventos de alta relevância;
- `CRITICA`: eventos críticos que exigem atenção prioritária.

Esses são os únicos valores aceitos para a classificação de severidade dos registros de log.
<br>

### Fluxo sugerido para os decorators:

```python
@router.put("/admin/suspender/{id}")
@auth_token
@require_permission("admin.suspender")
@log_register(acao="ADMIN_SUSPENDER", severidade="CRITICA")
async def suspender_admin(request: Request, id: int):
    ...
```

<br>

## Fluxo de execução do decorator

1. **Autenticação — `@auth_token`:** valida o token e disponibiliza a identificação do administrador em `request.state`.
2. **Autorização — `@require_permission`:** verifica se o administrador está ativo e se possui a permissão necessária para executar a operação.
3. **Execução — rota:** a função solicitada é executada.
4. **Auditoria — `@log_register`:**
   - Se a operação for concluída, registra o evento com `status_sucesso = True`.
   - Se ocorrer uma exceção, registra o evento com `status_sucesso = False` e severidade `AVISO`, e depois propaga a exceção.
5. **Persistência:** o registro é armazenado no `HAdmin` correspondente, preservando a rastreabilidade da ação.

<br>

## Resumo dos relacionamentos

| Relacionamento | Cardinalidade | Significado |
|---|---|---|
| `Log` → `LogCliente` | Herança | `LogCliente` especializa a classe base `Log`. |
| `Log` → `LogAdmin` | Herança | `LogAdmin` especializa a classe base `Log`. |
| `HCliente` → `LogCliente` | `1` para `0..*` | Um histórico de cliente pode registrar nenhum ou vários logs; cada log pertence a um único histórico. |
| `HAdmin` → `LogAdmin` | `1` para `0..*` | Um histórico de administrador pode registrar nenhum ou vários logs; cada log pertence a um único histórico. |

<br>

## Observações da modelagem

- A classe `Log` concentra os dados comuns, evitando repetição de atributos nas especializações.
- A separação entre `LogCliente` e `LogAdmin` permite distinguir auditoria de uso da plataforma e auditoria administrativa.
- Os registros são imutáveis para preservar a confiabilidade da auditoria.
- O histórico do cliente segue a regra de exclusão em cascata descrita para `Cliente` e `HCliente`.
- O histórico administrativo deve ser preservado mesmo após a remoção do administrador.
- A consulta aos logs administrativos de outros administradores é restrita aos níveis `ANALISTA` e `MASTER`.
