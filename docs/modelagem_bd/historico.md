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
| `HCliente` contém `LogCliente` | `HCliente` | (1,1) | Todo `LogCliente` pertence a exatamente um `HCliente` |
| | `LogCliente` | (0,N) | Um `HCliente` contém 0 ou N `LogCliente` |
| `Admin` possui `HAdmin` | `Admin` | (1,1) | Todo `Admin` possui exatamente um `HAdmin` |
| | `HAdmin` | (0,1) | Um `HAdmin` pertence a 0 ou 1 `Admin` (0 = `Admin` removido) |
| `HAdmin` registra `LogAdmin` | `HAdmin` | (1,1) | Todo `LogAdmin` pertence a exatamente um `HAdmin` |
| | `LogAdmin` | (0,N) | Um `HAdmin` registra 0 ou N `LogAdmin` |

<br>

## Modelagem ER (modelo relacional):
![ER Historico](../assets/ER_historico.jpeg)


### Resumo das chaves e regras de integridade:

| Tabela | FK | Referência | Constraints | Ação ao excluir o pai |
|---|---|---|---|---|
| `HCliente` | `cliente_id` | `Cliente.id` | UN, NN | `CASCADE` |
| `HAdmin` | `admin_id` | `Admin.id` | UN, nulável | `SET NULL` (histórico sobrevive) |
| `LogCliente` | `hcliente_id` | `HCliente.id` | NN | `CASCADE` |
| `LogAdmin` | `hadmin_id` | `HAdmin.id` | NN | `RESTRICT` (logs nunca em cascata) |

**Legenda:** PK = chave primária · FK = chave estrangeira · UN = valor único · NN = não nulo · DF = valor padrão

**Notas de modelagem:**
- Logs são imutáveis (append-only): sem `UPDATE` e sem `DELETE` pela aplicação.
- `HAdmin.admin_id` nulo e `admin_existe = false` indicam `Admin` removido.
- `Cliente` e `Admin` pertencem ao domínio de Usuário (externo): apenas `id` e `email` são mostrados.

<br>

## Modelo Entidade-Relacionamento (MER) — textual:

### Entidades e atributos:

**HCliente** (`Historico`):
- `id`: int — chave primária.
- `cliente_id`: inteiro — chave estrangeira para `Cliente`, único e obrigatório.
- `criado_em`: data e hora — obrigatório, padrão = momento atual.
- `ultima_edicao`: data e hora.

**HAdmin** (`Historico`):
- `id`: int — chave primária.
- `admin_id`: inteiro — chave estrangeira para `Admin`, único e opcional (nulo quando o `Admin` é removido).
- `admin_existe`: booleano — obrigatório, padrão = verdadeiro.
- `criado_em`: data e hora — obrigatório, padrão = momento atual.
- `ultima_edicao`: data e hora.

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
- A exclusão do `Admin` não remove o `HAdmin`: `admin_id` passa a nulo e `admin_existe` passa a falso.

**HAdmin registra LogAdmin** (1:N):
- Um `HAdmin` registra 0 ou N `LogAdmin`; um `LogAdmin` pertence a exatamente um `HAdmin`.
- Participação total de `LogAdmin`, parcial de `HAdmin`.
- A exclusão de um `HAdmin` é bloqueada enquanto existirem `LogAdmin` associados.

### Regras de negócio e restrições:
- **OBS 1**: Será criado uma entidade de backup que armazenará o email do admin e o id do seu histórico que será populada assim que um admin for removido.
- **OBS 2**: Admin_existe será um atributo derivado, `admin_existe` deve ser falso se, e somente se, `admin_id` for nulo.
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

### 3ª Forma Normal (3FN) — Atendida, com uma redundância deliberada
- `HCliente`: `cliente_id`, `criado_em` e `ultima_edicao` dependem apenas de `id`. Sem dependência transitiva.
- `HAdmin`: `admin_id`, `criado_em` e `ultima_edicao` dependem apenas de `id`.
- **Exceção — `HAdmin.admin_existe`:** o valor é derivável de `admin_id` (`admin_existe = (admin_id IS NOT NULL)`), o que é redundância. Foi mantido porque é um requisito explícito do domínio (sinalizar `Admin` removido de forma legível) e porque evita `JOIN` e checagem de nulo em listagens de histórico.

### Justificativa das decisões estruturais:
**Desnormalização esperada nos logs (recomendação):**
- Quando os atributos de `LogAdmin` forem definidos, o registro de auditoria deve gravar valores copiados do momento do evento (e-mail do `Admin`, nome do nível de acesso, chave da permissão), e não só chaves estrangeiras. Se o `Admin` for removido ou o nível de acesso for editado, o log precisa continuar legível. Isso é desnormalização intencional.

<br>

## Consultas em linguagem natural:

### Consultas de `Cliente`:
- Listar os históricos de `Cliente` editados nos últimos 30 dias.

**Explicação**:
- Entidade utilizada: `HCliente`
- É realizada uma consulta na tabela `HCliente` onde o atributo `ultima_edicao` é mais recente que 30 dias atrás.

### Consultas de `Admin`:
- A permissão executada por um dado `Admin` em dada data. 

**Explicação**: 
- Colsulta-se a tabela `HAdmin` 
- A partir da tupla obtida consulta-se a tabela `LogAdmin` onde a `data_hora` é igual a data buscada.
- Com a `acao` do log realiza-se uma consulta na tabela `Permissao` com base na `acao` (`acao` armazena `chave_permissao` da tabela `Permissao`) 