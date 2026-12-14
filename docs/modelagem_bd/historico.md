# 🗄️ Modelagem de Banco de Dados do domínio de Histórico:

<br>

## Descrição Geral
O domínio de Histórico se refere ao arquivamento das alterações feitas pelos atores da plataforma (`Cliente` e `Admin`). C8ada ator possui um histórico próprio (`HCliente` e `HAdmin`), que agrupa uma coleção de logs imutáveis (append-only), cada um registrando um evento ocorrido. O histórico de um `Cliente` é removido junto com ele, enquanto o histórico de um `Admin` é preservado mesmo após a sua remoção, garantindo a rastreabilidade das ações administrativas.

<br>

## Modelagem DER:

![DER Historico](../assets/DER_historico.jpeg)

### Cardinalidades (min, max):
A cardinalidade é expressa ao lado da entidade que participa da relação.

| Relacionamento | Entidade | Cardinalidade | Leitura |
|---|---|---|---|
| `Cliente` possui `HCliente` | `Cliente` | (1,1) | Todo `Cliente` possui exatamente um `HCliente` |
| | `HCliente` | (1,1) | Todo `HCliente` pertence a exatamente um `Cliente` |
| `HCliente` contém `LogCliente` | `HCliente` | (0,N) | Um `HCliente` contém 0 ou N `LogCliente` |
| | `LogCliente` | (1,1) | Todo `LogCliente` pertence a exatamente um `HCliente` |
| `Admin` possui `HAdmin` | `Admin` | (1,1) | Todo `Admin` possui exatamente um `HAdmin` |
| | `HAdmin` | (0,1) | Um `HAdmin` pertence a 0 ou 1 `Admin` (0 = `Admin` removido) |
| `HAdmin` registra `LogAdmin` | `HAdmin` | (0,N) | Um `HAdmin` registra 0 ou N `LogAdmin` |
| | `LogAdmin` | (1,1) | Todo `LogAdmin` pertence a exatamente um `HAdmin` |

<br>

## Modelagem ER (modelo relacional):
![ER Historico](../assets/ER_historico.jpeg)


### Resumo das chaves e regras de integridade:

| Tabela | FK | Referência | Constraints | Ação ao excluir o pai |
|---|---|---|---|---|
| `HCliente` | `cliente_id` | `Cliente.id` | UN, NN | `CASCADE` |
| `HAdmin` | `admin_id` | `Admin.id` | UN, nulável | `SET NULL` (histórico sobrevive) |
| `LogCliente` | `h_cliente_id` | `HCliente.id` | NN | `CASCADE` |
| `LogAdmin` | `h_admin_id` | `HAdmin.id` | NN | `RESTRICT` (logs nunca em cascata) |

**Legenda:** PK = chave primária · FK = chave estrangeira · UN = valor único · NN = não nulo · DF = valor padrão

**Notas de modelagem:**
- Logs são imutáveis (append-only): sem `UPDATE` e sem `DELETE` pela aplicação.
- `HAdmin.admin_id` nulo indica `Admin` removido (`admin_existe` é derivado dessa condição, sem coluna própria).
- `Cliente` e `Admin` pertencem ao domínio de Usuário (externo): apenas `id` e `email` são mostrados.

<br>

## Modelo Entidade-Relacionamento (MER) — textual:

### Entidades e atributos:

**HCliente** (`Historico`):
- `id`: int — chave primária.
- `cliente_id`: inteiro — chave estrangeira para `Cliente`, único e obrigatório.
- `data_criacao`: data e hora — obrigatório, padrão = momento atual.
- `ultima_edicao`: data e hora — atributo derivado (data e hora do último `LogCliente` do histórico), sem coluna própria.

**HAdmin** (`Historico`):
- `id`: int — chave primária.
- `admin_id`: inteiro — chave estrangeira para `Admin`, único e opcional (nulo quando o `Admin` é removido).
- `admin_existe`: booleano — atributo derivado (`admin_id IS NOT NULL`), sem coluna própria.
- `data_criacao`: data e hora — obrigatório, padrão = momento atual.
- `ultima_edicao`: data e hora — atributo derivado (data e hora do último `LogAdmin` do histórico), sem coluna própria.

**Cliente** e **Admin**: entidades do domínio de Usuário (externo), referenciadas por `id`.

### Relacionamentos:

**Cliente possui HCliente** (1:1):
- Um `Cliente` possui exatamente um `HCliente`; um `HCliente` pertence a exatamente um `Cliente`.
- Participação total nos dois lados.
- A exclusão do `Cliente` remove o `HCliente` em cascata.

**HCliente contém LogCliente** (1:N):
- Um `HCliente` contém 0 ou N `LogCliente`; um `LogCliente` pertence a exatamente um `HCliente`.
- Participação total de `LogCliente`, parcial de `HCliente`.
- A exclusão do `HCliente` remove seus `LogCliente` em cascata.

**Admin possui HAdmin** (1:1 opcional):
- Um `Admin` possui exatamente um `HAdmin`; um `HAdmin` pertence a 0 ou 1 `Admin`.
- Participação total de `Admin`, parcial de `HAdmin`.
- A exclusão do `Admin` não remove o `HAdmin`: `admin_id` passa a nulo e `admin_existe` (derivado) passa a falso.

**HAdmin registra LogAdmin** (1:N):
- Um `HAdmin` registra 0 ou N `LogAdmin`; um `LogAdmin` pertence a exatamente um `HAdmin`.
- Participação total de `LogAdmin`, parcial de `HAdmin`.
- A exclusão de um `HAdmin` é bloqueada enquanto existirem `LogAdmin` associados.

### Regras de negócio e restrições:
- **OBS 1**: Admin_existe será um atributo derivado, `admin_existe` deve ser falso se, e somente se, `admin_id` for nulo.
- O histórico de `Admin` é persistido mesmo depois da remoção do `Admin`; o histórico de `Cliente` é removido junto com o `Cliente`.
- Logs de `Admin` nunca são removidos em cascata.
- Apenas `Admins` com nível de acesso ANALISTA ou superior podem consultar `HAdmin` e `LogAdmin`.


<br>

## Normalização:

### 1ª Forma Normal (1FN) — Atendida
- Todos os atributos são atômicos, sem grupos repetidos.
- O atributo multivalorado `logs: Log[0..*]` do modelo UML foi resolvido com tabelas separadas (`LogCliente`, `LogAdmin`), ligadas ao histórico por chave estrangeira. Não há coleção dentro de coluna.

### 2ª Forma Normal (2FN) — Atendida
- Todas as tabelas têm chave primária simples (`id`, int). Não existe chave composta, portanto não há dependência parcial.

### 3ª Forma Normal (3FN) — Atendida
- `HCliente`: `cliente_id` e `data_criacao` dependem apenas de `id`. Sem dependência transitiva.
- `HAdmin`: `admin_id` e `data_criacao` dependem apenas de `id`.
- `admin_existe` e `ultima_edicao` são derivados (de `admin_id` e dos logs, respectivamente) e não são colunas, portanto não há redundância.

### Justificativa das decisões estruturais:
**Desnormalização esperada nos logs (recomendação):**
- Os atributos de `LogAdmin` já estão definidos no domínio de Log: o registro de auditoria grava valores copiados do momento do evento (nome do nível de acesso e chave da permissão, em `nivel_acesso_nome` e `permissao_chave`), e não só chaves estrangeiras. Se o `Admin` for removido ou o nível de acesso for editado, o log continua legível. Isso é desnormalização intencional.

<br>

## Consultas em linguagem natural:

### Consultas de `Cliente`:
- Listar os históricos de `Cliente` editados nos últimos 30 dias.

**Explicação**:
- Entidades utilizadas: `HCliente` e `LogCliente`
- É realizada uma consulta na tabela `LogCliente` onde `data_hora` é mais recente que 30 dias atrás, agrupando por `h_cliente_id` (a `ultima_edicao` de cada `HCliente` é o maior `data_hora` entre seus logs).

### Consultas de `Admin`:
- A permissão executada por um dado `Admin` em dada data. 

**Explicação**: 
- Colsulta-se a tabela `HAdmin` 
- A partir da tupla obtida consulta-se a tabela `LogAdmin` onde a `data_hora` é igual a data buscada.
- Com a `permissao_chave` do log realiza-se uma consulta na tabela `Permissao` onde `chave` é igual a `permissao_chave`.