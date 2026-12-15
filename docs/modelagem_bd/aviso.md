# Domínio de Aviso

> **Escopo:**   
> Domínio de Aviso (Alertas Normais, Alertas Cumulativos, Lembretes, Alertas de Monitoramento e Mensagens de Monitoramento)

---

<br>
<br>

# DER:

![DER Aviso](../assets/DER_aviso.png)

<br>
<br>

# Esquema Relacional:

![ER Aviso](../assets/ER_aviso.png)

<br>
<br>

# MER textual

## Visão geral:

O **Domínio de Aviso** descreve como a plataforma **Agend.ae** gera, programa e armazena as comunicações exibidas aos usuários (**Clientes** e **Administradores**) durante o uso do sistema.

Enquanto na camada de aplicação (POO) o domínio utiliza classes abstratas (`Aviso` e `Alerta`) para compartilhamento de atributos e comportamentos, no nível de banco de dados (DER e Esquema Relacional) optou-se por materializar diretamente as **entidades concretas** e suas associações, evitando tabelas genéricas vazias e colunas nulas:

1. **Alertas Normais (`AlertaNormal`):** Avisos automáticos individuais gerados quando uma tarefa específica ultrapassa o prazo sem ser concluída.
2. **Alertas Cumulativos (`AlertaCumulativo`):** Avisos automáticos gerados quando o total de tarefas vencidas de uma agenda atinge o limite de acúmulo definido pelo cliente.
3. **Lembretes (`Lembrete`):** Avisos personalizados programados pelo próprio cliente para receber um aviso antecipado sobre uma tarefa.
4. **Alertas de Monitoramento (`AlertaMonitoramento`):** Regras de vigilância cadastradas previamente para monitorar a execução de permissões administrativas sensíveis e definir os administradores inscritos para acompanhá-las.
5. **Mensagens de Monitoramento (`MensagemMonitoramento`):** Entidade fraca vinculada ao `AlertaMonitoramento`, responsável por registrar cada disparo ocorrido sempre que uma permissão monitorada é executada e controlar a leitura individual por administrador (`Admin_MensagemMonitoramento`).

## Entidades e Atributos

### Alerta Normal (`AlertaNormal`)
Representa o alerta automático individual disparado quando uma tarefa não é concluída dentro do prazo estipulado.

- **Identificador (`id`):** Código numérico único que identifica cada alerta normal no sistema (chave primária).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora em que o alerta foi gerado e disparado pelo sistema.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório que informa ao cliente sobre a tarefa que permaneceu vencida após o prazo.
- **Status de Leitura (`lida`):** Indicador booleano obrigatório que informa se o cliente já visualizou o alerta (`falso` por padrão).
- **Prioridade (`prioridade`):** Classificação obrigatória da urgência do alerta, refletindo a prioridade da tarefa associada.

### Alerta Cumulativo (`AlertaCumulativo`)
Representa o alerta automático disparado quando a quantidade de tarefas vencidas em uma agenda atinge o limite de acúmulo definido pelo cliente.

- **Identificador (`id`):** Código numérico único que identifica cada alerta cumulativo no sistema (chave primária).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora em que o alerta cumulativo foi disparado.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório que informa ao cliente sobre o acúmulo de tarefas vencidas naquela agenda.
- **Status de Leitura (`lida`):** Indicador booleano obrigatório que informa se o cliente já visualizou o alerta (`falso` por padrão).
- **Prioridade (`prioridade`):** Classificação obrigatória da urgência do alerta cumulativo.
- **Total de Tarefas Acumuladas (`total_tarefas_acumuladas`):** Valor numérico inteiro e obrigatório que registra a quantidade exata de tarefas vencidas contabilizadas no momento do disparo.

### Lembrete (`Lembrete`)
Representa um aviso personalizado configurado pelo cliente para ser notificado com antecedência sobre uma tarefa.

- **Identificador (`id`):** Código numérico único que identifica cada lembrete no sistema (chave primária).
- **Antecedência em Horas (`antecedencia_horas`):** Valor numérico inteiro e obrigatório que define quantas horas antes do horário da tarefa o aviso deve ser enviado (intervalo válido de `1` a `24` horas).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora programadas para o envio do lembrete, calculado a partir do horário limite da tarefa subtraído da antecedência escolhida.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório exibido ao cliente no momento do envio do lembrete.

### Alerta de Monitoramento (`AlertaMonitoramento`)
Representa a regra de vigilância cadastrada previamente para monitorar uma permissão administrativa específica.

- **Identificador (`id`):** Código numérico único que identifica a regra de monitoramento cadastrada (chave primária).
- **Data de Criação (`data_criacao`):** Registro obrigatório da data e hora em que a regra de monitoramento foi ativada no sistema.
- **Descrição (`descricao`):** Texto obrigatório que identifica o propósito do monitoramento daquela permissão.

### Mensagem de Monitoramento (`MensagemMonitoramento` — Entidade Fraca)
Representa cada ocorrência individual disparada quando um administrador executa uma permissão que possui um `AlertaMonitoramento` ativo. Por ser uma entidade fraca sem identificador próprio, sua existência depende diretamente do `AlertaMonitoramento` ao qual pertence e do registro de auditoria (`LogAdmin`) que originou o evento, sendo identificada pela chave primária composta `(alerta_monitoramento_id, log_id)`.

- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora exatas em que a permissão monitorada foi executada e o disparo ocorreu.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório detalhando qual administrador executou a permissão monitorada e os dados da ocorrência.
- **Prioridade (`prioridade`):** Classificação obrigatória da urgência da mensagem disparada.

<br>
<br>

## Relacionamentos e Cardinalidades

### Relacionamento entre Tarefa e Alerta Normal (`Associa-se a`)
- **Descrição:** Vincula um alerta de vencimento individual à tarefa específica que ultrapassou o prazo sem conclusão.
- **Cardinalidade:**
  - Uma **Tarefa** pode possuir **zero ou no máximo 1 Alerta Normal** — cardinalidade `(0, 1)`.
  - Um **Alerta Normal** está associado a **exatamente 1 Tarefa** — cardinalidade `(1, 1)`.
- **Regra Prática:** Tarefas concluídas dentro do prazo não geram alerta normal. Caso uma tarefa seja excluída, seu respectivo alerta normal é removido em cascata.

### Relacionamento entre Agenda e Alerta Cumulativo (`Notifica`)
- **Descrição:** Associa os alertas de acúmulo de tarefas vencidas à agenda correspondente.
- **Cardinalidade:**
  - Uma **Agenda** pode possuir **zero ou vários Alertas Cumulativos** — cardinalidade `(0, N)`.
  - Um **Alerta Cumulativo** está associado a **exatamente 1 Agenda** — cardinalidade `(1, 1)`.
- **Regra Prática:** O disparo ocorre automaticamente sempre que a contagem de tarefas vencidas da agenda atinge o valor definido no atributo `limite_acumulo_alerta` da `Agenda`. A exclusão da agenda remove em cascata seus alertas cumulativos.

### Relacionamento entre Tarefa e Lembrete (`Lembra`)
- **Descrição:** Vincula um lembrete agendado à tarefa que será lembrada ao cliente.
- **Cardinalidade:**
  - Uma **Tarefa** pode possuir **zero ou no máximo 1 Lembrete** — cardinalidade `(0, 1)`.
  - Um **Lembrete** está vinculado a **exatamente 1 Tarefa** — cardinalidade `(1, 1)`.
- **Regra Prática:** O cliente escolhe se deseja programar um lembrete para a tarefa. Caso o horário da tarefa ou a antecedência sejam alterados, a `data_envio` do lembrete é recalculada. Se a tarefa for excluída, o lembrete vinculado é removido em cascata.

### Relacionamento entre Permissão e Alerta de Monitoramento (`Monitora`)
- **Descrição:** Vincula uma regra de monitoramento à permissão administrativa específica que será vigiada pelo sistema.
- **Cardinalidade:**
  - Uma **Permissão** pode possuir **zero ou no máximo 1 Alerta de Monitoramento** — cardinalidade `(0, 1)`.
  - Um **Alerta de Monitoramento** está vinculado a **exatamente 1 Permissão** — cardinalidade `(1, 1)`.
- **Regra Prática:** Evita a necessidade de alterar a estrutura da entidade `Permissao`; caso exista um registro de `AlertaMonitoramento` vinculado àquela permissão, ela é considerada monitorada.

### Relacionamento entre Administrador e Alerta de Monitoramento (`Recebe`)
- **Descrição:** Define quais administradores estão inscritos para receber os avisos gerados por cada regra de monitoramento.
- **Cardinalidade:**
  - Um **Administrador** pode estar inscrito em **zero ou vários Alertas de Monitoramento** — cardinalidade `(0, N)`.
  - Um **Alerta de Monitoramento** pode notificar **zero ou vários Administradores** — cardinalidade `(0, N)`.
- **Implementação Relacional (`Admin_AlertaMonitoramento`):** Tabela associativa intermediária (`admin_id`, `alerta_monitoramento_id`) que registra cada par válido entre um administrador inscrito e uma regra de monitoramento.

### Relacionamento Identificador entre Alerta de Monitoramento e Mensagem de Monitoramento (`Dispara`)
- **Descrição:** Relacionamento identificador entre a entidade forte `AlertaMonitoramento` e a entidade fraca `MensagemMonitoramento`, registrando cada disparo ocorrido.
- **Cardinalidade:**
  - Um **Alerta de Monitoramento** pode gerar **zero ou várias Mensagens de Monitoramento** ao longo do tempo — cardinalidade `(0, N)`.
  - Uma **Mensagem de Monitoramento** pertence a **exatamente 1 Alerta de Monitoramento** — cardinalidade `(1, 1)`.
- **Regra Prática:** A existência de uma `MensagemMonitoramento` depende obrigatoriamente de um `AlertaMonitoramento` ativo. Caso o monitoramento seja removido, todas as suas mensagens disparadas são excluídas em cascata (`ON DELETE CASCADE`).

### Relacionamento entre LogAdmin e Mensagem de Monitoramento (`Origina`)
- **Descrição:** Rastreia qual registro de auditoria (`LogAdmin`) motivou a criação daquela mensagem de monitoramento, compondo a chave primária `(alerta_monitoramento_id, log_id)` da entidade fraca.
- **Cardinalidade:**
  - Um **LogAdmin** pode originar **zero ou no máximo 1 Mensagem de Monitoramento** — cardinalidade `(0, 1)`.
  - Uma **Mensagem de Monitoramento** está associada a **exatamente 1 LogAdmin** — cardinalidade `(1, 1)`.

### Relacionamento de Leitura entre Administrador e Mensagem de Monitoramento (`Lê`)
- **Descrição:** Controla individualmente se cada administrador inscrito já visualizou uma mensagem de monitoramento disparada.
- **Cardinalidade:**
  - Um **Administrador** pode ler **zero ou várias Mensagens de Monitoramento** — cardinalidade `(0, N)`.
  - Uma **Mensagem de Monitoramento** pode ser lida por **zero ou vários Administradores** — cardinalidade `(0, N)`.
- **Implementação Relacional (`Admin_MensagemMonitoramento`):** Tabela associativa (`admin_id`, `alerta_monitoramento_id`, `log_id`, `lida`) que armazena o status booleano individual `lida` (`falso` por padrão) para cada administrador notificado.

<br>
<br>

## Regras de Negócio e Restrições de Integridade

1. **Unicidade de Vínculos `1:0..1`:** As chaves estrangeiras `tarefa_id` (em `AlertaNormal` e `Lembrete`), `permissao_id` (em `AlertaMonitoramento`) e `log_id` (em `MensagemMonitoramento`) possuem restrição de unicidade (`UNIQUE`), impedindo duplicidade de registros para o mesmo evento ou configuração.
2. **Intervalo de Antecedência do Lembrete:** O atributo `antecedencia_horas` em `Lembrete` admite apenas valores inteiros no intervalo de `1` a `24` horas antes do horário da tarefa.
3. **Entidade Fraca e Chave Composta:** `MensagemMonitoramento` não possui `id` próprio; sua chave primária é composta por `(alerta_monitoramento_id, log_id)`, propagando exclusão em cascata a partir de `AlertaMonitoramento` (`ON DELETE CASCADE`) e restringindo exclusão em `LogAdmin` (`ON DELETE RESTRICT`).
4. **Controle Individual de Leitura:** A visualização das mensagens de monitoramento é registrada por administrador na tabela associativa `Admin_MensagemMonitoramento` por meio do atributo booleano `lida` (`falso` por padrão).
5. **Fronteiras de Domínio (Referência):**
  - `AlertaNormal` `(0..1)` e `Lembrete` `(0..1)` relacionam-se com `Tarefa` `(1:1)` do domínio de **Quadro/Tarefa**, propagando exclusão em cascata.
  - `AlertaCumulativo` `(0..N)` relaciona-se com `Agenda` `(1:1)` do domínio de **Agenda**, propagando exclusão em cascata.
  - `AlertaMonitoramento` relaciona-se com `Permissao` `(1:1)` e `Admin` `(N:N)` do domínio de **Usuário**, enquanto `MensagemMonitoramento` relaciona-se com `LogAdmin` `(1:1)` do domínio de **Histórico/Log** e com `Admin` `(N:N)` via `Admin_MensagemMonitoramento`.

<br>
<br>

# Normalização:

## 1FN:
Atomicidade verificada de todos os atributos.

**Justificativa:** como não há nenhum atributo multivalorado ou composto neste domínio, todas as tabelas (`AlertaNormal`, `AlertaCumulativo`, `Lembrete`, `AlertaMonitoramento`, `Admin_AlertaMonitoramento`, `MensagemMonitoramento` e `Admin_MensagemMonitoramento`) foram concebidas naturalmente em coerência com a primeira forma normal.

## 2FN:
Ausência de dependência funcional parcial e coerência com a **1FN**.

**Justificativa:** as tabelas com chave primária simples `id` (`AlertaNormal`, `AlertaCumulativo`, `Lembrete` e `AlertaMonitoramento`) atendem automaticamente à 2FN. Nas três tabelas com chave primária composta:
- `Admin_AlertaMonitoramento (admin_id, alerta_monitoramento_id)`: não possui atributos não chave.
- `MensagemMonitoramento (alerta_monitoramento_id, log_id)`: como `log_id` possui restrição de unicidade (`UNIQUE`), todos os atributos não chave (`data_envio`, `mensagem`, `prioridade`) dependem da chave primária inteira.
- `Admin_MensagemMonitoramento (admin_id, alerta_monitoramento_id, log_id)`: o atributo `lida` depende exclusivamente da combinação completa entre o administrador e a mensagem específica disparada.

## 3FN:
Ausência de dependência funcional transitiva e conformidade com a **2FN**.

**Justificativa:** nenhum atributo não chave determina unicamente um outro atributo não chave em nenhuma das tabelas do domínio.

**Exemplo de um caso ruim:** se `MensagemMonitoramento` armazenasse o atributo `permissao_chave`, seria um exemplo de dependência funcional transitiva, pois `(alerta_monitoramento_id, log_id)` definiria `alerta_monitoramento_id` e este, por sua vez, definiria `permissao_chave`, invalidando a `3FN`.

<br>
<br>

# Consultas em Linguagem Natural:

_Desejo listar todas as mensagens de monitoramento disparadas para um determinado administrador que possuem prioridade ALTA e ainda não foram lidas por ele._
- **Tabelas utilizadas:** `MensagemMonitoramento` e `Admin_MensagemMonitoramento`.
- Consulta-se a tabela associativa **Admin_MensagemMonitoramento** filtrando pelo `admin_id` desejado e por `lida = falso`, realizando a junção com **MensagemMonitoramento** através da chave primária composta `(alerta_monitoramento_id, log_id)`.
- Em seguida, filtram-se os registros de **MensagemMonitoramento** com `prioridade = 'ALTA'`, retornando o histórico de mensagens disparadas (`mensagem` e `data_envio`) ordenado por `data_envio` decrescente.

_Desejo consultar todas as tarefas que possuem simultaneamente um lembrete programado e um alerta normal não lido gerado por atraso._
- **Tabelas utilizadas:** `AlertaNormal`, `Lembrete` e `Tarefa`.
- Realiza-se a junção entre **AlertaNormal** e **Tarefa** (`AlertaNormal.tarefa_id = Tarefa.id`) filtrando pelos alertas cujo atributo `lida` seja igual a `falso`.
- Em seguida, realiza-se a junção com **Lembrete** (`Tarefa.id = Lembrete.tarefa_id`), retornando apenas as tarefas que possuem correspondência em ambas as tabelas, juntamente com a mensagem do alerta normal, a `antecedencia_horas` do lembrete e suas respectivas datas de envio.