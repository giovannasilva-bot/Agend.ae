# Domínio de Log

> **Escopo:**  
> Domínio de Log (Auditoria de Clientes, Auditoria Administrativa e Históricos)

---

# DER

![DER do Domínio de Log](../assets/DER_dominio_log.png)

---

# Esquema Relacional

![Esquema Relacional do Domínio de Log](../assets/ER_dominio_log.png)

A especialização foi mapeada utilizando uma tabela para cada subtipo concreto: `LogCliente` e `LogAdmin`. Os atributos comuns aos registros de auditoria são incorporados diretamente nessas tabelas, sem a criação de uma tabela física para a superclasse `Log`.

As colunas `h_cliente_id` e `h_admin_id` são chaves estrangeiras introduzidas no mapeamento relacional para implementar os relacionamentos `REGISTRA`. Elas não são atributos próprios das entidades no DER conceitual; representam, no esquema relacional, as associações apresentadas no modelo conceitual.

## Relações

- **HCliente**(`id` PK, `cliente_id` FK externa UNIQUE NOT NULL, `data_criacao` NOT NULL DEFAULT CURRENT_TIMESTAMP)
- **LogCliente**(`id` PK, `h_cliente_id` FK NOT NULL → HCliente.`id`, `data_hora` NOT NULL, `acao` NOT NULL, `descricao`, `ip_origem`, `status_sucesso` NOT NULL, `severidade` NOT NULL, `entidade_afetada`, `entidade_id`)
- **HAdmin**(`id` PK, `admin_id` FK externa UNIQUE NULL, `data_criacao` NOT NULL DEFAULT CURRENT_TIMESTAMP)
- **LogAdmin**(`id` PK, `h_admin_id` FK NOT NULL → HAdmin.`id`, `id_admin` NOT NULL, `data_hora` NOT NULL, `acao` NOT NULL, `descricao`, `ip_origem`, `status_sucesso` NOT NULL, `severidade` NOT NULL, `nivel_acesso_nome`, `permissao_chave`, `alvo_id`)

**Referências externas:** `HCliente.cliente_id`, `HAdmin.admin_id` e `LogAdmin.id_admin` identificam registros do Domínio de Usuário. Essas referências não são chaves estrangeiras para tabelas locais deste esquema separado.

**Unicidade:** `HCliente.cliente_id` é único e obrigatório, garantindo um único histórico por cliente. `HAdmin.admin_id` é único, mas pode ser nulo após a remoção do administrador. Já `LogAdmin.id_admin` identifica o administrador responsável por cada registro de auditoria e permanece armazenado para preservar a identificação histórica da autoria da ação.

**Preservação dos registros:** a exclusão de um cliente remove seu histórico e os respectivos registros de `LogCliente`, conforme a regra de integração entre os domínios. A remoção de um administrador não remove seu histórico nem os registros de `LogAdmin`; apenas `HAdmin.admin_id` passa a ser nulo.

---

# MER textual

## Visão geral

O **Domínio de Log** descreve como a plataforma **Agend.ae** registra e organiza eventos para fins de auditoria e rastreabilidade. A modelagem utiliza a entidade geral `Log` como conceito de organização dos atributos comuns, com duas especializações:

1. **LogCliente:** registra ações realizadas pelos clientes, identificando a entidade afetada e o respectivo registro.
2. **LogAdmin:** registra ações administrativas, identificando o administrador responsável, seu nível de acesso, a permissão utilizada e o alvo da ação.

No esquema relacional, os atributos comuns são incorporados diretamente nas tabelas `LogCliente` e `LogAdmin`, sem uma tabela física para a superclasse `Log`.

Os registros são organizados em históricos específicos: `HCliente` e `HAdmin`. Este documento mantém o domínio separado do Domínio de Usuário; portanto, `Cliente` e `Admin` não são representados como entidades no DER de Log. Seus identificadores são mantidos como referências externas.

## Entidades e Atributos

### Log

Representa a entidade geral que reúne os atributos comuns aos registros de auditoria. Sua especialização é total e disjunta: todo registro deve pertencer a exatamente um dos subtipos, `LogCliente` ou `LogAdmin`.

- **Identificador (`id`):** código único que identifica cada registro de log (chave primária).
- **Data e Hora (`data_hora`):** data e hora em que o evento foi registrado, gerada automaticamente no padrão UTC no momento da persistência.
- **Ação (`acao`):** identifica a operação realizada no sistema.
- **Descrição (`descricao`):** descrição textual do evento registrado.
- **IP de Origem (`ip_origem`):** endereço IP de origem da requisição que gerou o registro.
- **Status de Sucesso (`status_sucesso`):** indica se a operação foi concluída com sucesso ou se ocorreu uma falha.
- **Severidade (`severidade`):** classifica o nível de importância do evento registrado.

### LogCliente

Representa os registros de auditoria referentes às ações realizadas pelos clientes na plataforma. Herda conceitualmente os atributos comuns da entidade `Log`. Seus registros são imutáveis e não podem ser editados ou excluídos individualmente pela aplicação.

- **Identificador (`id`):** código único que identifica o registro de auditoria de cliente (chave primária).
- **Entidade Afetada (`entidade_afetada`):** identifica o tipo de entidade ou recurso que foi modificado pela ação.
- **Identificador da Entidade (`entidade_id`):** identifica o registro específico da entidade afetada.
- **Identificador do Histórico (`h_cliente_id`):** coluna de chave estrangeira criada no esquema relacional para implementar o relacionamento `REGISTRA` com `HCliente`; não é atributo próprio de `LogCliente` no DER conceitual.

### LogAdmin

Representa os registros de auditoria referentes às ações realizadas pelos administradores. Herda conceitualmente os atributos comuns da entidade `Log`. Seus registros são imutáveis e não podem ser editados ou excluídos pela aplicação.

- **Identificador (`id`):** código único que identifica o registro de auditoria administrativa (chave primária).
- **Identificador do Administrador (`id_admin`):** identifica o administrador responsável pela ação por meio de uma referência externa ao Domínio de Usuário. É mantido no registro para preservar a autoria histórica, mesmo após a remoção do administrador.
- **Nome do Nível de Acesso (`nivel_acesso_nome`):** armazena o nome do nível de acesso do administrador no momento da operação, preservando o contexto histórico mesmo que o nível seja alterado posteriormente.
- **Chave da Permissão (`permissao_chave`):** armazena a chave da permissão utilizada na ação administrativa, preservando o contexto histórico mesmo que a permissão seja alterada ou removida posteriormente.
- **Identificador do Alvo (`alvo_id`):** identifica o alvo da ação administrativa.
- **Identificador do Histórico (`h_admin_id`):** coluna de chave estrangeira criada no esquema relacional para implementar o relacionamento `REGISTRA` com `HAdmin`; não é atributo próprio de `LogAdmin` no DER conceitual.

### HCliente

Representa o histórico responsável por agrupar os registros de auditoria associados a um cliente.

- **Identificador (`id`):** código único que identifica cada histórico de cliente (chave primária).
- **Identificador do Cliente (`cliente_id`):** referência externa ao cliente correspondente no Domínio de Usuário. É único e obrigatório, garantindo que cada cliente possua apenas um histórico.
- **Data de Criação (`data_criacao`):** registra a data e hora de criação do histórico, sendo obrigatória e gerada automaticamente com o horário atual.
- **Última Edição (`ultima_edicao`):** atributo derivado, obtido a partir da data e hora do registro mais recente em `LogCliente`. Não é armazenado como coluna.

### HAdmin

Representa o histórico responsável por agrupar os registros de auditoria associados a um administrador.

- **Identificador (`id`):** código único que identifica cada histórico administrativo (chave primária).
- **Identificador do Administrador (`admin_id`):** referência externa ao administrador correspondente no Domínio de Usuário. É único e pode ser nulo após a remoção do administrador.
- **Administrador Existente (`admin_existe`):** atributo derivado que indica se o administrador ainda existe. É verdadeiro quando `admin_id` possui valor e falso quando é nulo. Não é armazenado como coluna.
- **Data de Criação (`data_criacao`):** registra a data e hora de criação do histórico, sendo obrigatória e gerada automaticamente com o horário atual.
- **Última Edição (`ultima_edicao`):** atributo derivado, obtido a partir da data e hora do registro mais recente em `LogAdmin`. Não é armazenado como coluna.

## Relacionamentos e Cardinalidades

### Especialização de Log

- **Regra prática:** um evento de cliente é representado em `LogCliente`; um evento administrativo é representado em `LogAdmin`. Não existem registros genéricos sem subtipo nem registros simultaneamente dos dois subtipos.
- **Mapeamento relacional:** os atributos comuns de `Log` são incorporados às tabelas dos subtipos concretos. Portanto, não existe uma tabela física `Log` no esquema relacional.

### Relacionamento entre HCliente e LogCliente (`Registra`)

- **Descrição:** associa cada registro de `LogCliente` ao histórico de cliente correspondente.
- **Cardinalidade:**
  - Um **HCliente** pode registrar **zero ou vários LogCliente** — cardinalidade `(0, N)`.
  - Cada **LogCliente** pertence a **exatamente um HCliente** — cardinalidade `(1, 1)`.
- **Regra prática:** um histórico pode existir sem logs, mas cada log de cliente deve estar vinculado a um único histórico.

### Relacionamento entre HAdmin e LogAdmin (`Registra`)

- **Descrição:** associa cada registro de `LogAdmin` ao histórico administrativo correspondente.
- **Cardinalidade:**
  - Um **HAdmin** pode registrar **zero ou vários LogAdmin** — cardinalidade `(0, N)`.
  - Cada **LogAdmin** pertence a **exatamente um HAdmin** — cardinalidade `(1, 1)`.
- **Regra prática:** um histórico administrativo pode existir sem logs, mas cada log administrativo deve estar vinculado a um único histórico.

### Referências ao Domínio de Usuário

- Cada `Cliente` possui exatamente um histórico `HCliente`, identificado por `cliente_id`. Cada `HCliente` pertence a exatamente um `Cliente`.
- Cada administrador possui exatamente um histórico `HAdmin`. Enquanto o administrador existir, `admin_id` identifica esse administrador; após sua remoção, o atributo recebe valor nulo (`NULL`), sem excluir o histórico.
- Como o DER de Log foi definido como separado, essas referências são documentadas, mas os relacionamentos com as entidades `Cliente` e `Admin` não são desenhados neste domínio.

## Regras de Negócio e Restrições de Integridade

1. **Especialização Total e Disjunta:** todo registro de `Log` deve pertencer a `LogCliente` ou `LogAdmin`, nunca aos dois simultaneamente.
2. **Imutabilidade dos Registros:** os registros de log não podem ser editados manualmente após sua criação, preservando a confiabilidade das informações de auditoria. A aplicação não deve disponibilizar operações de atualização ou exclusão individual desses registros.
3. **Registro Automático de Data e Hora:** o atributo `data_hora` deve ser gerado automaticamente no padrão UTC no momento da persistência.
4. **Registro de Sucessos e Falhas:** o atributo `status_sucesso` deve indicar se a operação foi concluída ou se ocorreu uma falha relevante para auditoria.
5. **Identificação sem E-mail:** os registros não devem armazenar o e-mail do responsável. A identificação deve utilizar os identificadores próprios das entidades, evitando manter no log um dado de contato que pode ser alterado posteriormente.
6. **Separação dos Registros:** ações de clientes devem ser registradas em `LogCliente`, enquanto ações administrativas devem ser registradas em `LogAdmin`.
7. **Histórico de Cliente:** a exclusão de um `Cliente` remove em cascata seu histórico `HCliente` e, consequentemente, os registros de `LogCliente` associados.
8. **Preservação do Histórico Administrativo:** após a remoção de um administrador, o atributo `HAdmin.admin_id` deve receber valor nulo (`NULL`), preservando o histórico administrativo. Os registros de `LogAdmin` não devem ser removidos em cascata e devem permanecer armazenados.
9. **Restrição de Consulta Administrativa:** somente administradores com nível de acesso `ANALISTA` ou `MASTER` podem consultar registros de `LogAdmin` de outros administradores.
10. **Unicidade dos Históricos:** cada cliente pode possuir apenas um histórico `HCliente`, e cada administrador pode possuir apenas um histórico `HAdmin`. Os atributos `HCliente.cliente_id` e `HAdmin.admin_id` devem ser únicos. O atributo `HAdmin.admin_id` pode ser nulo após a remoção do administrador.
11. **Vínculo dos Logs:** cada `LogCliente` deve estar associado a um único `HCliente`, e cada `LogAdmin` a um único `HAdmin`.
12. **Preservação da Autoria Administrativa:** `LogAdmin.id_admin` deve permanecer preenchido nos registros históricos, mesmo após a remoção do administrador. Esse identificador não deve ser confundido com `HAdmin.admin_id`, que pode receber `NULL`.

---

# Normalização

> **Observação:** a análise abaixo considera o esquema relacional proposto nesta modelagem. A confirmação formal das formas normais depende das dependências funcionais e das restrições efetivamente implementadas no banco.

## 1FN

Atomicidade verificada dos atributos apresentados.

**Justificativa:** os atributos de `LogCliente`, `LogAdmin`, `HCliente` e `HAdmin` representam valores individuais. Não há indicação de atributos multivalorados ou listas armazenadas em uma única coluna. A coleção de registros de log de cada histórico é representada por registros próprios relacionados por chaves estrangeiras, e não por uma coleção armazenada em uma coluna.

## 2FN

Ausência de dependência funcional parcial e conformidade com a **1FN**.

**Justificativa:** as relações propostas utilizam chaves primárias simples (`id`) nas tabelas `LogCliente`, `LogAdmin`, `HCliente` e `HAdmin`. Não há chave primária composta com atributos não chave dependentes apenas de parte da chave.

## 3FN

Ausência de dependência funcional transitiva e conformidade com a **2FN**.

**Justificativa:** os atributos descritivos de cada registro dependem da chave primária da respectiva relação. Os dados de nível de acesso e permissão armazenados em `LogAdmin` representam o contexto da ação no momento em que ocorreu, preservando a informação histórica mesmo que esses dados sejam alterados posteriormente. Os atributos derivados `admin_existe` e `ultima_edicao` não são armazenados como colunas.

---

# Consultas em Linguagem Natural

*Desejo saber quais ações foram realizadas por determinado administrador.*

- **Tabelas utilizadas:** `LogAdmin` e `HAdmin`.
- Consulta-se `LogAdmin`, filtrando pelo atributo `id_admin` correspondente ao administrador desejado.
- Relaciona-se `LogAdmin` com `HAdmin` por meio de `h_admin_id`.
- Podem ser apresentados `acao`, `descricao`, `data_hora`, `status_sucesso` e `severidade` para detalhar as operações realizadas.

*Desejo encontrar os registros de auditoria relacionados a uma entidade específica.*

- **Tabelas utilizadas:** `LogCliente` e `HCliente`.
- Consulta-se `LogCliente`, filtrando pelos atributos `entidade_afetada` e `entidade_id`.
- Relaciona-se `LogCliente` com `HCliente` por meio de `h_cliente_id`.
- Podem ser apresentados `acao`, `descricao`, `data_hora`, `ip_origem`, `status_sucesso` e `severidade` para detalhar os registros encontrados.
