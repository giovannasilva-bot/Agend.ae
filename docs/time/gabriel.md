# Acompanhamento de Responsabilidades:

> Antônio Gabriel Sampaio | Gabrielsampp

# POO:

## 01 - Modelagem do domínio de Histórico:

Realizei a modelagem UML e a documentação referentes ao domínio de Histórico, responsável pelo arquivamento das alterações feitas pelos atores da plataforma e pela organização dos logs de cada um deles.

**Mapeei as classes:**
- `Historico (ABC)`: classe abstrata base dos históricos.
- `HCliente (Historico)`: histórico de um cliente, responsável por agrupar os logs das suas ações.
- `HAdmin (Historico)`: histórico de um administrador, responsável por agrupar os logs das suas ações administrativas.

**Defini os principais atributos e comportamentos:**
- `id`
- `criado_em`
- `ultima_edicao`
- `admin_existe` (em `HAdmin`)
- `getId()`, `addLog()` e `getLogs()`

**Além disso, defini as regras de negócio:**
- Todo cliente possui exatamente um histórico, removido em cascata junto com o cliente.
- Todo administrador possui exatamente um histórico, preservado mesmo após a remoção do administrador.
- `admin_existe` como atributo derivado, calculado a partir de `admin_id` (nulo indica administrador removido).
- Consulta ao histórico de administradores restrita aos níveis de acesso ANALISTA ou superior.
- O `backup` é preenchido sempre que um `admin` é excluído.

## 02 - Definição dos relacionamentos com os domínios de Usuário e Log:

Alinhei a integração do domínio de Histórico com os domínios de Usuário e de Log, definindo o tipo de cada relação.

**Estabeleci os seguintes relacionamentos:**
- `Cliente` e `HCliente`: composição (1 para 1).
- `Admin` e `HAdmin`: agregação (1 para 0..1), pois o histórico possui ciclo de vida independente do administrador.
- `HCliente` e `LogCliente`: composição (1 para 0..*).
- `HAdmin` e `LogAdmin`: composição (1 para 0..*).
- Herança de `Historico` por `HCliente` e `HAdmin`.

---

<br>

# BD:

## 01 - Modelagem do banco de dados do domínio de Histórico:

Realizei a modelagem do banco de dados do domínio de Histórico, abrangendo o DER, o ER (modelo relacional) e o MER textual, com a documentação seguindo o padrão do domínio de Usuário.

**Mapeei as entidades:**
- `HCliente`
- `HAdmin`


**Defini o mapeamento da herança:**
- `Historico` é abstrato e não vira tabela.
- Cada classe concreta possui a sua própria tabela, com os atributos comuns replicados.

## 02 - Definição dos relacionamentos, cardinalidades e integridade referencial:

**Estabeleci os seguintes relacionamentos:**
- Um `Cliente` possui exatamente um `HCliente` e um `HCliente` pertence a exatamente um `Cliente` (1,1 e 1,1).
- Um `Admin` possui exatamente um `HAdmin` e um `HAdmin` pertence a 0 ou 1 `Admin` (1,1 e 0,1).
- Um `HCliente` contém de 0 a N `LogCliente` e cada `LogCliente` pertence a exatamente um `HCliente` (0,N e 1,1).
- Um `HAdmin` registra de 0 a N `LogAdmin` e cada `LogAdmin` pertence a exatamente um `HAdmin` (0,N e 1,1).

**Defini as regras de integridade referencial:**
- `HCliente` removido em cascata junto com o `Cliente` (`ON DELETE CASCADE`).
- `HAdmin` preservado após a remoção do `Admin`, com `admin_id` nulo (`ON DELETE SET NULL`).
- Unicidade de `cliente_id` em `HCliente` e de `admin_id` em `HAdmin`, garantindo a relação 1:1.

## 03 - Normalização e justificativa das decisões:

Analisei o esquema relacional e documentei a aderência às formas normais, com justificativa.

**Atividades realizadas:**
- Verificação da 1FN, 2FN e 3FN.
- Identificação de `admin_existe` como redundância derivável de `admin_id` e documentação da decisão.
- Justificativa da escolha de uma tabela por classe concreta em relação à tabela única e à tabela-base com filhas.

## 04 - Consultas em linguagem natural:

Elaborei as consultas do domínio de Histórico em linguagem natural, separadas por tipo de ator, cada uma com a sua explicação.

**Consultas definidas:**
- Históricos de clientes editados nos últimos 30 dias.
- Permissão executada por um dado Admin em dada data.

## 05 - Resumo para apresentação e amostra de dados:

Elaborei o resumo do domínio para a apresentação e uma amostra mínima de dados.

**Atividades realizadas:**
- Resumo com objetivo, tipos de histórico, relacionamentos, regras de negócio e normalização.
- Tabelas de exemplo com entre 5 e 10 tuplas, respeitando chaves primárias, estrangeiras e restrições de unicidade.
- Dados coerentes com a amostra do domínio de Usuário, incluindo históricos de administradores removidos.

## 06 - Representação visual da modelagem:

Elaborei os diagramas de UML, DER e ER do domínio de Histórico.

**Atividades realizadas:**
- Organização das entidades e atributos.
- Representação das cardinalidades (`1`, `0..1` e `0..*`).
- Identificação das relações entre `Cliente` e `HCliente`, `Admin` e `HAdmin`, e entre históricos e logs.
- Diferenciação dos históricos de clientes e de administradores.
- Revisão da estrutura de acordo com as regras de negócio definidas.