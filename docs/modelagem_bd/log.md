# Domínio de Log

> **Escopo:**  
> Domínio de Log (Auditoria de Clientes, Auditoria Administrativa e Históricos)

---

# DER:

![DER do Domínio de Log](../assets/DER_dominio_log.png)

O DER mantém o Domínio de Log separado do Domínio de Usuário. Por isso, `CLIENTE` e `ADMIN` não aparecem como entidades neste diagrama. Os atributos `cliente_id` e `id_admin` permanecem como referências externas.

A especialização de `LOG` é **total e disjunta**: todo registro pertence a exatamente um dos subtipos (`LOG_CLIENTE` ou `LOG_ADMIN`).

---

# Esquema Relacional:

![Esquema Relacional do Domínio de Log](../assets/ER_dominio_log.png)

A especialização foi mapeada utilizando uma tabela para a superclasse `LOG` e uma tabela para cada subtipo. O atributo `id` dos subtipos é simultaneamente chave primária e chave estrangeira para `LOG`.

As colunas `h_cliente_id` e `h_admin_id` são chaves estrangeiras introduzidas no mapeamento relacional para implementar os relacionamentos `REGISTRA`. Elas não são atributos próprios das entidades no DER conceitual; representam, no esquema relacional, as associações apresentadas no modelo conceitual.

## Relações

- **LOG**(`id` PK, `data_hora`, `acao`, `descricao`, `ip_origem`, `status_sucesso`, `severidade`)
- **H_CLIENTE**(`id` PK, `cliente_id`)
- **LOG_CLIENTE**(`id` PK/FK → LOG.`id`, `h_cliente_id` FK → H_CLIENTE.`id`, `entidade_afetada`, `entidade_id`)
- **H_ADMIN**(`id` PK, `id_admin`)
- **LOG_ADMIN**(`id` PK/FK → LOG.`id`, `h_admin_id` FK → H_ADMIN.`id`, `id_admin`, `nivel_acesso_nome`, `permissao_chave`, `alvo_id`)

**Referências externas:** `H_CLIENTE.cliente_id`, `H_ADMIN.id_admin` e `LOG_ADMIN.id_admin` identificam registros do Domínio de Usuário, mas não são chaves estrangeiras para tabelas locais deste esquema separado. Essa decisão também evita que a remoção de um administrador apague ou inviabilize a preservação dos registros de auditoria.

**Unicidade:** `cliente_id` em `H_CLIENTE` e `id_admin` em `H_ADMIN` não são únicos, pois um cliente ou administrador pode possuir vários históricos.

---

# MER textual

## Visão geral:

O **Domínio de Log** descreve como a plataforma **Agend.ae** registra e organiza eventos para fins de auditoria e rastreabilidade. A modelagem utiliza a classe/entidade geral `LOG`, que reúne os dados comuns aos registros, e duas especializações:

1. **LogCliente:** registra ações realizadas pelos clientes, identificando a entidade afetada e o respectivo registro.
2. **LogAdmin:** registra ações administrativas, identificando o administrador responsável, seu nível de acesso, a permissão utilizada e o alvo da ação.

Os registros são organizados em históricos específicos: `H_CLIENTE` e `H_ADMIN`. Este documento mantém o domínio separado do Domínio de Usuário; portanto, `CLIENTE` e `ADMIN` não são representados como entidades no DER de Log. Seus identificadores são mantidos como referências externas.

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

Representa os registros de auditoria referentes às ações realizadas pelos clientes na plataforma. Herda os atributos da entidade `Log`.

- **Identificador (`id`):** identifica o registro especializado e referencia o registro correspondente em `Log` (chave primária e estrangeira).
- **Entidade Afetada (`entidade_afetada`):** identifica o tipo de entidade ou recurso que foi modificado pela ação.
- **Identificador da Entidade (`entidade_id`):** identifica o registro específico da entidade afetada.
- **Identificador do Histórico (`h_cliente_id`):** coluna de chave estrangeira criada no esquema relacional para implementar o relacionamento `REGISTRA` com `HCliente`; não é atributo próprio de `LogCliente` no DER conceitual.

### LogAdmin

Representa os registros de auditoria referentes às ações realizadas pelos administradores. Herda os atributos da entidade `Log`.

- **Identificador (`id`):** identifica o registro especializado e referencia o registro correspondente em `Log` (chave primária e estrangeira).
- **Identificador do Administrador (`id_admin`):** identifica o administrador responsável pela ação por meio de uma referência externa ao Domínio de Usuário.
- **Nome do Nível de Acesso (`nivel_acesso_nome`):** registra o nível de acesso do administrador no momento da operação.
- **Chave da Permissão (`permissao_chave`):** identifica a permissão utilizada para executar a ação administrativa.
- **Identificador do Alvo (`alvo_id`):** identifica o alvo da ação administrativa.
- **Identificador do Histórico (`h_admin_id`):** coluna de chave estrangeira criada no esquema relacional para implementar o relacionamento `REGISTRA` com `HAdmin`; não é atributo próprio de `LogAdmin` no DER conceitual.

### HCliente

Representa o histórico responsável por agrupar os registros de auditoria associados a um cliente.

- **Identificador (`id`):** código único que identifica cada histórico de cliente (chave primária).
- **Identificador do Cliente (`cliente_id`):** referência externa ao cliente correspondente no Domínio de Usuário. Não é único, pois um cliente pode possuir vários históricos.

### HAdmin

Representa o histórico responsável por agrupar os registros de auditoria associados a um administrador.

- **Identificador (`id`):** código único que identifica cada histórico administrativo (chave primária).
- **Identificador do Administrador (`id_admin`):** referência externa ao administrador correspondente no Domínio de Usuário. Não é único, pois um administrador pode possuir vários históricos.

## Relacionamentos e Cardinalidades

### Especialização de Log (`ISA`)

- **Descrição:** a entidade `Log` reúne os atributos comuns aos registros e é especializada em `LogCliente` e `LogAdmin`.
- **Restrições:**
  - **Total:** todo registro de `Log` deve pertencer a uma especialização.
  - **Disjunta:** cada registro de `Log` pertence a apenas uma especialização.
- **Regra prática:** um evento de cliente é representado em `LogCliente`; um evento administrativo é representado em `LogAdmin`. Não existem registros genéricos sem subtipo nem registros simultaneamente dos dois subtipos.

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

- Um cliente pode possuir vários históricos `HCliente`; cada `HCliente` identifica um cliente por `cliente_id`.
- Um administrador pode possuir vários históricos `HAdmin`; cada `HAdmin` identifica um administrador por `id_admin`.
- Como o DER de Log foi definido como separado, essas referências são documentadas, mas os relacionamentos com as entidades `Cliente` e `Admin` não são desenhados neste domínio.

## Regras de Negócio e Restrições de Integridade

1. **Especialização Total e Disjunta:** todo registro de `Log` deve pertencer a `LogCliente` ou `LogAdmin`, nunca aos dois simultaneamente.
2. **Imutabilidade dos Registros:** os registros de log não podem ser editados manualmente após sua criação, preservando a confiabilidade das informações de auditoria.
3. **Registro Automático de Data e Hora:** o atributo `data_hora` deve ser gerado automaticamente no padrão UTC no momento da persistência.
4. **Registro de Sucessos e Falhas:** o atributo `status_sucesso` deve indicar se a operação foi concluída ou se ocorreu uma falha relevante para auditoria.
5. **Identificação sem E-mail:** os registros não devem armazenar o e-mail do responsável. A identificação deve utilizar os identificadores próprios das entidades, evitando manter no log um dado de contato que pode ser alterado posteriormente.
6. **Separação dos Registros:** ações de clientes devem ser registradas em `LogCliente`, enquanto ações administrativas devem ser registradas em `LogAdmin`.
7. **Histórico de Cliente:** a exclusão de um `Cliente` remove em cascata seus históricos `HCliente` e, consequentemente, os registros de `LogCliente` associados, conforme a regra de integração descrita no domínio.
8. **Preservação do Histórico Administrativo:** os registros de `LogAdmin` não devem ser removidos em cascata. Eles permanecem persistidos em `HAdmin` mesmo após a inativação ou remoção do administrador responsável.
9. **Restrição de Consulta Administrativa:** somente administradores com nível de acesso `ANALISTA` ou `MASTER` podem consultar registros de `LogAdmin` de outros administradores.
10. **Múltiplos Históricos:** um cliente ou administrador pode possuir vários históricos. Portanto, `HCliente.cliente_id` e `HAdmin.id_admin` não possuem restrição de unicidade.
11. **Vínculo dos Logs:** cada `LogCliente` deve estar associado a um único `HCliente`, e cada `LogAdmin` a um único `HAdmin`.

---

# Normalização

> **Observação:** a análise abaixo considera o esquema relacional proposto nesta modelagem. A confirmação formal das formas normais depende das dependências funcionais e das restrições efetivamente implementadas no banco.

## 1FN:

Atomicidade verificada dos atributos apresentados.

**Justificativa:** os atributos de `LOG`, `LOG_CLIENTE`, `LOG_ADMIN`, `H_CLIENTE` e `H_ADMIN` representam valores individuais. Não há indicação de atributos multivalorados ou listas armazenadas em uma única coluna.

## 2FN:

Ausência de dependência funcional parcial e conformidade com a **1FN**.

**Justificativa:** as relações propostas utilizam chaves primárias simples (`id`) nas tabelas principais e nos históricos. Nas tabelas de especialização, `id` é a chave primária e também referencia `LOG.id`. Não há chave primária composta com atributos não chave dependentes apenas de parte da chave.

## 3FN:

Ausência de dependência funcional transitiva e conformidade com a **2FN**.

**Justificativa:** no esquema proposto, os atributos descritivos de cada registro dependem da chave primária da respectiva relação. Os dados de nível de acesso e permissão registrados em `LOG_ADMIN` representam o contexto da ação no momento em que ocorreu, conforme a finalidade de auditoria histórica descrita para o domínio.

**Atenção:** a validação definitiva da 3FN deve considerar as dependências funcionais reais e a decisão de manter `nivel_acesso_nome` e `permissao_chave` como retrato histórico no log.

---

# Consultas em Linguagem Natural

*Desejo consultar todos os registros de ações administrativas que não foram concluídas com sucesso.*

- **Tabelas utilizadas:** `LOG_ADMIN`, `LOG` e `H_ADMIN`.
- Consulta-se `LOG`, selecionando os registros cujo atributo `status_sucesso` seja `false`.
- Relaciona-se o resultado com `LOG_ADMIN` por meio de `LOG_ADMIN.id = LOG.id`.
- O vínculo com `H_ADMIN` permite identificar o histórico ao qual cada registro está associado.

*Desejo encontrar todas as ações administrativas classificadas com severidade CRITICO.*

- **Tabelas utilizadas:** `LOG_ADMIN`, `LOG` e `H_ADMIN`.
- Consulta-se `LOG`, filtrando os registros cujo atributo `severidade` corresponda a `CRITICO`.
- Relaciona-se com `LOG_ADMIN` para recuperar o administrador responsável, a permissão utilizada e o alvo da ação.

*Desejo saber quais ações foram realizadas por determinado administrador.*

- **Tabelas utilizadas:** `LOG_ADMIN`, `LOG` e `H_ADMIN`.
- Consulta-se `LOG_ADMIN`, filtrando pelo atributo `id_admin` correspondente ao administrador desejado.
- Relaciona-se `LOG_ADMIN` com `LOG` por meio de `id`.
- Podem ser apresentados `acao`, `descricao`, `data_hora`, `status_sucesso` e `severidade` para detalhar as operações realizadas.

*Desejo encontrar os registros de auditoria relacionados a uma entidade específica.*

- **Tabelas utilizadas:** `LOG_CLIENTE` e `LOG`.
- Consulta-se `LOG_CLIENTE`, filtrando pelos atributos `entidade_afetada` e `entidade_id`.
- Relaciona-se com `LOG` por meio de `LOG_CLIENTE.id = LOG.id` para recuperar a data, a ação, a descrição, o IP de origem, o status e a severidade.

*Desejo descobrir qual foi a última ação administrativa realizada utilizando uma permissão específica.*

- **Tabelas utilizadas:** `LOG_ADMIN`, `LOG` e `H_ADMIN`.
- Consulta-se `LOG_ADMIN`, filtrando pelo atributo `permissao_chave` correspondente à permissão desejada.
- Relaciona-se `LOG_ADMIN` com `LOG` por meio de `id`.
- Os registros são ordenados por `data_hora` em ordem decrescente.
- Retorna-se o registro mais recente, permitindo identificar a ação, o administrador responsável e o resultado da operação.
