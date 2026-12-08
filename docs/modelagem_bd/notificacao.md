# Domínio de Notificação

> **Escopo:**   
> Domínio de Notificação (Alertas Normais, Alertas Cumulativos, Lembretes, Alertas de Monitoramento e Mensagens de Monitoramento)

---

<br>
<br>

# DER:

![DER Notificacao](../assets/DER_notificacao.png)

<br>
<br>

# Esquema Relacional:

![ER Notificacao](../assets/ER_notificacao.png)

<br>
<br>

# MER textual

## Visão geral:

O **Domínio de Notificação** descreve como a plataforma **Agend.ae** gera, programa e armazena as comunicações exibidas aos usuários (**Clientes** e **Administradores**) durante o uso do sistema.

Enquanto na camada de aplicação (POO) o domínio utiliza classes abstratas (`Notificacao` e `Alerta`) para compartilhamento de atributos e comportamentos, no nível de banco de dados (DER e Esquema Relacional) optou-se por materializar diretamente as **entidades concretas** e suas associações, evitando tabelas genéricas vazias e colunas nulas:

1. **Alertas Normais (`AlertaNormal`):** Avisos automáticos individuais gerados quando uma tarefa específica ultrapassa o prazo sem ser concluída.
2. **Alertas Cumulativos (`AlertaCumulativo`):** Avisos automáticos gerados quando o total de tarefas pendentes de uma agenda atinge o limite de acúmulo definido pelo cliente.
3. **Lembretes (`Lembrete`):** Avisos personalizados programados pelo próprio cliente para receber uma notificação antecipada sobre uma tarefa.
4. **Alertas de Monitoramento (`AlertaMonitoramento`):** Configurações de vigilância cadastradas para monitorar a execução de permissões administrativas sensíveis e definir os administradores responsáveis por acompanhá-las.
5. **Mensagens de Monitoramento (`MensagemMonitoramento`):** Entidade fraca vinculada ao `AlertaMonitoramento`, responsável por registrar cada disparo ocorrido sempre que uma permissão monitorada é executada.

## Entidades e Atributos

### Alerta Normal (`AlertaNormal`)
Representa o alerta automático individual disparado quando uma tarefa não é concluída dentro do prazo estipulado.

- **Identificador (`id`):** Código numérico único que identifica cada alerta normal no sistema (chave primária).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora em que o alerta foi gerado e disparado pelo sistema.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório que informa ao cliente sobre a tarefa que permaneceu pendente após o prazo.
- **Status de Leitura (`lida`):** Indicador booleano obrigatório que informa se o cliente já visualizou o alerta (`falso` por padrão).
- **Prioridade (`prioridade`):** Classificação obrigatória da urgência do alerta, refletindo a prioridade da tarefa associada.

### Alerta Cumulativo (`AlertaCumulativo`)
Representa o alerta automático disparado quando a quantidade de tarefas pendentes em uma agenda atinge o limite de acúmulo definido pelo cliente.

- **Identificador (`id`):** Código numérico único que identifica cada alerta cumulativo no sistema (chave primária).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora em que o alerta cumulativo foi disparado.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório que informa ao cliente sobre o acúmulo de tarefas pendentes naquela agenda.
- **Status de Leitura (`lida`):** Indicador booleano obrigatório que informa se o cliente já visualizou o alerta (`falso` por padrão).
- **Prioridade (`prioridade`):** Classificação obrigatória da urgência do alerta cumulativo.
- **Total de Tarefas Acumuladas (`total_tarefas_acumuladas`):** Valor numérico inteiro e obrigatório que registra a quantidade exata de tarefas pendentes contabilizadas no momento do disparo.

### Lembrete (`Lembrete`)
Representa uma notificação personalizada configurada pelo cliente para ser avisado com antecedência sobre uma tarefa.

- **Identificador (`id`):** Código numérico único que identifica cada lembrete no sistema (chave primária).
- **Antecedência em Horas (`antecedencia_horas`):** Valor numérico inteiro e obrigatório que define quantas horas antes do horário da tarefa o aviso deve ser enviado (intervalo válido de `1` a `24` horas).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora programadas para o envio do lembrete, calculado a partir do horário limite da tarefa subtraído da antecedência escolhida.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório exibido ao cliente no momento do envio do lembrete.

### Alerta de Monitoramento (`AlertaMonitoramento`)
Representa a regra de vigilância cadastrada previamente para monitorar uma permissão administrativa específica.

- **Identificador (`id`):** Código numérico único que identifica o monitoramento cadastrado (chave primária).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora em que o monitoramento foi ativado/configurado no sistema.
- **Mensagem (`mensagem`):** Descrição textual obrigatória que identifica o propósito do monitoramento daquela permissão.
- **Status de Leitura (`lida`):** Indicador booleano obrigatório de controle de visualização (`falso` por padrão).
- **Prioridade (`prioridade`):** Classificação obrigatória da criticidade do monitoramento configurado.

### Mensagem de Monitoramento (`MensagemMonitoramento` — Entidade Fraca)
Representa cada ocorrência individual disparada quando um administrador executa uma permissão que possui um `AlertaMonitoramento` ativo. Por ser uma entidade fraca, sua existência depende diretamente do `AlertaMonitoramento` ao qual pertence.

- **Identificador (`id`):** Código numérico único identificador do disparo (chave primária).
- **Data de Envio (`data_envio`):** Registro obrigatório da data e hora exatas em que a permissão monitorada foi executada e o disparo ocorreu.
- **Mensagem (`mensagem`):** Conteúdo textual obrigatório detalhando qual administrador executou a permissão monitorada e os dados da ocorrência.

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
- **Descrição:** Associa os alertas de acúmulo de tarefas pendentes à agenda correspondente.
- **Cardinalidade:**
  - Uma **Agenda** pode possuir **zero ou vários Alertas Cumulativos** — cardinalidade `(0, N)`.
  - Um **Alerta Cumulativo** está associado a **exatamente 1 Agenda** — cardinalidade `(1, 1)`.
- **Regra Prática:** O disparo ocorre automaticamente sempre que a contagem de tarefas pendentes da agenda atinge o valor definido no atributo `limite_acumulo_alerta` da `Agenda`. A exclusão da agenda remove em cascata seus alertas cumulativos.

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
- **Implementação Relacional (`Admin_AlertaMonitoramento`):** Como um administrador pode acompanhar várias permissões monitoradas e um monitoramento pode avisar vários administradores, o modelo relacional utiliza uma tabela associativa intermediária (`Admin_AlertaMonitoramento`) que registra cada par válido entre um administrador (`admin_id`) e um alerta de monitoramento (`alerta_monitoramento_id`).

### Relacionamento Identificador entre Alerta de Monitoramento e Mensagem de Monitoramento (`Dispara`)
- **Descrição:** Relacionamento identificador entre a entidade forte `AlertaMonitoramento` e a entidade fraca `MensagemMonitoramento`, registrando cada disparo ocorrido.
- **Cardinalidade:**
  - Um **Alerta de Monitoramento** pode gerar **zero ou várias Mensagens de Monitoramento** ao longo do tempo — cardinalidade `(0, N)`.
  - Uma **Mensagem de Monitoramento** pertence a **exatamente 1 Alerta de Monitoramento** — cardinalidade `(1, 1)`.
- **Regra Prática:** A existência de uma `MensagemMonitoramento` depende obrigatoriamente de um `AlertaMonitoramento` ativo. Caso o monitoramento seja removido, todas as suas mensagens disparadas são excluídas em cascata.

### Relacionamento entre LogAdmin e Mensagem de Monitoramento (`Origina`)
- **Descrição:** Rastreia qual registro de auditoria (`LogAdmin`) motivou a criação daquela mensagem de monitoramento.
- **Cardinalidade:**
  - Um **LogAdmin** pode originar **zero ou no máximo 1 Mensagem de Monitoramento** — cardinalidade `(0, 1)`.
  - Uma **Mensagem de Monitoramento** está associada a **exatamente 1 LogAdmin** — cardinalidade `(1, 1)`.

<br>
<br>

## Regras de Negócio e Restrições de Integridade

1. **Unicidade de Vínculos `1:0..1`:** As chaves estrangeiras `tarefa_id` (em `AlertaNormal` e `Lembrete`), `permissao_id` (em `AlertaMonitoramento`) e `log_id` (em `MensagemMonitoramento`) possuem restrição de unicidade (`UNIQUE`), impedindo duplicidade de registros para o mesmo evento ou configuração.
2. **Intervalo de Antecedência do Lembrete:** O atributo `antecedencia_horas` em `Lembrete` admite apenas valores inteiros no intervalo de `1` a `24` horas antes do horário da tarefa.
3. **Dependência de Existência (Entidade Fraca):** Nenhuma `MensagemMonitoramento` pode ser inserida sem estar vinculada a um `AlertaMonitoramento` válido e a um `LogAdmin` correspondente, propagando exclusão em cascata quando o monitoramento pai for removido.
4. **Fronteiras de Domínio (Referência):**
  - `AlertaNormal` `(0..1)` e `Lembrete` `(0..1)` relacionam-se com `Tarefa` `(1:1)` do domínio de **Quadro/Tarefa**, propagando exclusão em cascata.
  - `AlertaCumulativo` `(0..N)` relaciona-se com `Agenda` `(1:1)` do domínio de **Agenda**, propagando exclusão em cascata.
  - `AlertaMonitoramento` relaciona-se com `Permissao` `(1:1)` e `Admin` `(N:N)` do domínio de **Usuário**, enquanto `MensagemMonitoramento` relaciona-se com `LogAdmin` `(1:1)` do domínio de **Log**.

<br>
<br>

# Normalização:

## 1FN:
Atomicidade verificada de todos os atributos.

**Justificativa:** como não há nenhum atributo multivalorado ou composto neste domínio, todas as tabelas (`AlertaNormal`, `AlertaCumulativo`, `Lembrete`, `AlertaMonitoramento`, `Admin_AlertaMonitoramento` e `MensagemMonitoramento`) foram concebidas naturalmente em coerência com a primeira forma normal.

## 2FN:
Ausência de dependência funcional parcial e coerência com a **1FN**.

**Justificativa:** como há apenas uma chave composta modelada no respectivo domínio, não há possibilidade de haver dependência funcional parcial nas demais tabelas (que possuem chave primária simples `id`). A exceção se encontra na tabela associativa entre `Admin` e `AlertaMonitoramento` (`Admin_AlertaMonitoramento`), onde não há dependência funcional parcial devido a não haver atributos não chave na relação.

## 3FN:
Ausência de dependência funcional transitiva e conformidade com a **2FN**.

**Justificativa:** nenhum atributo não chave determina unicamente um outro atributo não chave em nenhuma das tabelas do domínio.

**Exemplo de um caso ruim:** se `MensagemMonitoramento` armazenasse o atributo `permissao_chave`, seria um exemplo de dependência funcional transitiva, pois `MensagemMonitoramento.id` definiria `alerta_monitoramento_id` (ou `log_id`) e este, por sua vez, `permissao_chave`, invalidando a `3FN`.

<br>
<br>

# Consultas em Linguagem Natural:

_Desejo listar todas as mensagens de monitoramento disparadas para um determinado administrador que pertencem a alertas de monitoramento de prioridade ALTA e ainda não lidos._
- **Tabelas utilizadas:** `MensagemMonitoramento`, `AlertaMonitoramento` e `Admin_AlertaMonitoramento`.
- Consulta-se a tabela associativa **Admin_AlertaMonitoramento** filtrando pelo `admin_id` desejado e realiza-se a junção com **AlertaMonitoramento** (`Admin_AlertaMonitoramento.alerta_monitoramento_id = AlertaMonitoramento.id`), selecionando apenas os registros com `prioridade = 'ALTA'` e `lida = falso`.
- A partir das tuplas filtradas de **AlertaMonitoramento**, realiza-se a junção com **MensagemMonitoramento** (`AlertaMonitoramento.id = MensagemMonitoramento.alerta_monitoramento_id`), retornando o histórico de mensagens disparadas (`mensagem` e `data_envio`) ordenado por `data_envio` decrescente.

_Desejo consultar todas as tarefas que possuem simultaneamente um lembrete programado e um alerta normal não lido gerado por atraso._
- **Tabelas utilizadas:** `AlertaNormal`, `Lembrete` e `Tarefa`.
- Realiza-se a junção entre **AlertaNormal** e **Tarefa** (`AlertaNormal.tarefa_id = Tarefa.id`) filtrando pelos alertas cujo atributo `lida` seja igual a `falso`.
- Em seguida, realiza-se a junção com **Lembrete** (`Tarefa.id = Lembrete.tarefa_id`), retornando apenas as tarefas que possuem correspondência em ambas as tabelas, juntamente com a mensagem do alerta normal, a `antecedencia_horas` do lembrete e suas respectivas datas de envio.