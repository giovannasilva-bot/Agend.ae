# Acompanhamento de Responsabilidades:

> Maria Giovanna Siqueira da Silva | giovannasilva-bot

# POO:

## 01 - Modelagem do domínio de Log:

Realizei a modelagem UML e a documentação referentes ao domínio de Log, responsável pela auditoria e rastreabilidade das ações realizadas na plataforma.

**Mapeei as classes:**
- `Log (ABC)`: classe abstrata base dos registros.
- `LogCliente (Log)`: responsável por registrar as ações realizadas pelos clientes.
- `LogAdmin (Log)`: responsável por registrar as ações administrativas.

**Defini os principais atributos:**
- `id`
- `data_hora`
- `acao`
- `descricao`
- `ip_origem`
- `status_sucesso`
- `severidade`

**Além disso, defini as regras de negócio:**
- Imutabilidade dos registros após sua criação.
- Geração automática de data e hora no padrão UTC.
- Diferenciação entre registros de clientes e administradores.
- Identificação do administrador por meio de `id_admin`.
- Preservação dos registros administrativos mesmo após a remoção do administrador.

## 02 - Definição do Decorator de Log:

Alinhei a proposta de funcionamento do decorator `@log_register`, responsável por automatizar a captura e persistência dos registros de auditoria.

**Defini o fluxo de execução:**
- Integração com `@auth_token` e `@require_permission`.
- Captura automática do IP de origem.
- Identificação do administrador, nível de acesso e permissão utilizada.
- Identificação do alvo da operação.
- Registro de operações concluídas com sucesso e de falhas.
- Persistência dos registros vinculados ao `HAdmin`.

**Também revisei a identificação dos registros:**
- Retirada da utilização do e-mail como identificação do administrador nos logs.
- Utilização de `id_admin` como identificador, evitando inconsistências caso o e-mail seja alterado futuramente.

---

<br>

# BD:

## 01 - Modelagem do banco de dados do domínio de Log:

Realizei a representação e análise dos relacionamentos entre as estruturas de Log e Histórico, considerando a separação dos registros de clientes e administradores.

**Mapeei as entidades:**
- `H_CLIENTE`
- `H_ADMIN`
- `LOG_CLIENTE`
- `LOG_ADMIN`

## 02 - Definição dos relacionamentos e cardinalidades:

**Estabeleci os seguintes relacionamentos:**
- Um `H_CLIENTE` pode possuir de 0 a N registros de `LOG_CLIENTE`.
- Cada `LOG_CLIENTE` pertence a exatamente um `H_CLIENTE`.
- Um `H_ADMIN` pode possuir de 0 a N registros de `LOG_ADMIN`.
- Cada `LOG_ADMIN` pertence a exatamente um `H_ADMIN`.

## 03 - Representação visual da modelagem:

Elaborei os diagramas no Draw.io para representar a estrutura das entidades, seus atributos e relacionamentos.

**Atividades realizadas:**
- Organização das entidades e atributos.
- Representação das cardinalidades (`1` e `0..*`).
- Identificação das relações entre históricos e logs.
- Diferenciação dos registros de clientes e administradores.
- Revisão da estrutura de acordo com as regras de negócio definidas.