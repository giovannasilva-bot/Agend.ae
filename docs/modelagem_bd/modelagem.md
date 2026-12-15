# Modelagem do Banco de Dados

Este arquivo apresenta a modelagem do banco de dados do projeto, descrevendo todas as entidades do sistema, suas particularidades, relacionamentos e restrições de integridade. Reúne também o diagrama entidade-relacionamento, o esquema relacional completo, a análise de normalização e exemplos de consultas em linguagem natural.

---
## DER (Modelo Entidade-Relacionamento)
![DER geral do Agend.ae](../assets/DER_geral.png)

---
## Esquema Relacional
![Esquema relacional geral do Agend.ae](../assets/ER_geral.png)
---

# Requisitos:
| ID       | Descrição |
| ---- | ---- |
| **RF01** | O sistema deve permitir o cadastro de novos clientes|
| **RF02** | O sistema deve permitir o cadastro de novos admins|
| **RF03** | O sistema deve permitir a autenticação de um usuário (admin ou cliente)|
| **RF04** | O sistema deve permitir a criação de agendas por um cliente|
| **RF05** | O sistema deve permitir a criação de quadros associados a uma agenda por um cliente|
| **RF06** | O sistema deve permitir a criação de tarefas associadas a um quadro por um cliente|
| **RF07** | O sistema deve permitir a definição de prioridade de uma tarefa por um cliente|
| **RF08** | O sistema deve permitir a definição do prazo de conclusão de uma tarefa por um cliente |
| **RF09** | O sistema deve disparar alertas automáticos sempre que uma tarefa tem prazo estourado |
| **RF10** | O sistema deve disparar alertas automáticos sempre que a quantidade de tarefas vencidas atingir o limite definido pela agenda |
| **RF11** | O sistema deve permitir que o usuário consulte suas informações por filtros |
| **RF12** | O sistema deve disparar alertas de monitoramento a admins específicos sempre que uma funcionalidade sensível for executada |
| **RF13** | O sistema deve permitir a alteração do nível de acesso de um admin por outro admin com o nível de acesso necessário |
| **RF14** | O sistema deve permitir a inativação de um admin por outro admin com o nível de acesso necessário |
| **RF15** | O sistema deve permitir a consulta dos históricos de outros admins por um admin com nível de acesso necessário |
| **RF16** | O sistema deve permitir a criação de níveis de acesso conforme a necessidade dos admins |
| **RF17** | O sistema deve permitir a consulta de métricas da plataforma por admins com acesso necessário |
| **RNF01** | O sistema deve garantir a confidencialidade e integridade dos dados dos usuários, exigindo autenticação válida para acesso a rotas privadas. |
| **RNF02** | O sistema deve garantir a segurança do acesso de usuarios com criptografia para dados sensíveis. |
| **RNF03** | O sistema deve garantir a autorização estrita nas operações administrativas, validando as permissões do cargo no servidor antes de executar qualquer função sensível. |


<br>
<br>

# Entidades

<!-- Encaixem a modelagem de vocês neste arquivo -->

## Domínio de Usuário (Agend.ae)
##### [Arquivo detalhado](./usuario.md)

### Resumo

* **Objetivo do Domínio:** Organizar, identificar e controlar o acesso de todas as pessoas que utilizam a plataforma **Agend.ae**, separando de forma independente os usuários finais da equipe de gestão.
* **Perfis de Usuário:**
  * **Clientes:** Usuários finais que utilizam o aplicativo para gerenciar rotinas, tarefas, quadros e agendas pessoais.
  * **Administradores (`Admin`):** Moderadores responsáveis por monitorar a plataforma e gerenciar permissões internas.
* **Controle de Acesso (RBAC):** A segurança administrativa é baseada em **Níveis de Acesso** (cargos/perfis como *Leitor*, *Analista* e *Master*) que agrupam **Permissões** específicas (ações autorizadas no sistema).
* **Principais Relacionamentos:**
  * `Admin` **(1,1)** $\leftrightarrow$ **(0,N)** `NivelAcesso`: Todo administrador possui obrigatoriamente um nível de acesso, mas um nível pode existir sem administradores vinculados.
  * `NivelAcesso` **(0,N)** $\leftrightarrow$ **(0,N)** `Permissao`: Relacionamento muitos-para-muitos resolvido no modelo relacional pela tabela associativa `NivelAcesso_Libera_Permissao`.
* **Regras de Negócio e Integridade:**
  * **Unicidade:** E-mails (`Cliente` e `Admin`), nomes de níveis de acesso e chaves de permissão não podem se repetir.
  * **Atributo Derivado:** A `idade` do cliente existe apenas no DER (nível conceitual), sendo calculada em tempo de execução a partir de `data_nascimento`.
  * **Controle de Estado (`ativo`):** Contas inativas (`false`) ficam bloqueadas para alterações; no caso de administradores, a inativação revoga imediatamente suas permissões.
  * **Normalização:** O domínio atende integralmente às **1FN, 2FN e 3FN** (atributos atômicos e ausência de dependências parciais ou transitivas).

### Amostra Mínima de Dados

### `Cliente`
| id (PK) | email | nome | imagem_perfil | data_criacao | data_atualizacao | senha_hash | ativo | data_nascimento |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | ana.silva@email.com | Ana Clara Silva | clara.png | 2026-01-10 08:30:00 | 2026-02-15 14:20:00 | `$2b$10$a1b2c3d4e5f6g7h8i9j0` | true | 1998-05-14 |
| 2 | bruno.souza@email.com | Bruno Souza | `NULL` | 2026-01-12 10:15:00 | `NULL` | `$2b$10$k1l2m3n4o5p6q7r8s9t0` | true | 1995-11-22 |
| 3 | carla.mendes@email.com | Carla Mendes | mendes.png | 2026-01-18 19:45:00 | 2026-03-01 09:10:00 | `$2b$10$u1v2w3x4y5z6a7b8c9d0` | true | 2001-03-08 |
| 4 | diego.lima@email.com | Diego Lima | `NULL` | 2026-02-02 11:00:00 | 2026-02-20 16:40:00 | `$2b$10$e1f2g3h4i5j6k7l8m9n0` | false | 1990-07-30 |
| 5 | eduarda.rocha@email.com | Eduarda Rocha | duda.png | 2026-02-14 15:22:00 | `NULL` | `$2b$10$o1p2q3r4s5t6u7v8w9x0` | true | 2003-09-19 |
| 6 | felipe.costa@email.com | Felipe Costa | felipe.png | 2026-03-05 09:05:00 | 2026-03-10 18:00:00 | `$2b$10$y1z2a3b4c5d6e7f8g9h0` | true | 1987-12-03 |

---

### `NivelAcesso`
| id (PK) | nome |
| :---: | :--- |
| 1 | LEITOR |
| 2 | ANALISTA |
| 3 | MASTER |
| 4 | SUPORTE |
| 5 | AUDITOR |

---

### `Permissao`
| id (PK) | chave | descricao |
| :---: | :--- | :--- |
| 1 | `metricas.visualizar` | Permite consultar painéis e relatórios gerais de métricas da plataforma. |
| 2 | `historico.consultar_por_id` | Permite consultar o histórico detalhado de ações de um usuário específico por ID. |
| 3 | `cliente.inativar` | Permite desativar a conta de um cliente em caso de violação de termos. |
| 4 | `admin.suspender` | Permite suspender ou inativar o acesso de outros administradores. |
| 5 | `admin.criar` | Permite cadastrar novos administradores e atribuir níveis de acesso. |
| 6 | `permissao.gerenciar` | Permite criar, editar e vincular permissões aos níveis de acesso. |

---

### `Admin`
| id (PK) | email | nome | imagem_perfil | data_criacao | data_atualizacao | senha_hash | ativo | ultimo_acesso | nivel_acesso_id (FK) |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| 1 | marcos.master@agend.ae | Marcos Oliveira | marc.png | 2025-11-01 09:00:00 | 2026-01-05 10:00:00 | `$2b$12$adm1hash9988776655` | true | 2026-03-15 14:30:00 | 3 |
| 2 | juliana.analista@agend.ae | Juliana Ferreira | ju.png | 2025-11-15 10:30:00 | `NULL` | `$2b$12$adm2hash1122334455` | true | 2026-03-14 17:45:00 | 2 |
| 3 | rafael.analista@agend.ae | Rafael Santos | `NULL` | 2025-12-01 14:00:00 | 2026-02-10 11:20:00 | `$2b$12$adm3hash6677889900` | true | 2026-03-14 09:15:00 | 2 |
| 4 | beatriz.leitor@agend.ae | Beatriz Almeida | rafael.png | 2026-01-20 08:45:00 | `NULL` | `$2b$12$adm4hash5544332211` | true | 2026-03-12 16:00:00 | 1 |
| 5 | lucas.suporte@agend.ae | Lucas Pereira | `NULL` | 2026-02-01 13:10:00 | 2026-03-01 15:00:00 | `$2b$12$adm5hash0099887766` | false | 2026-02-28 18:20:00 | 4 |
| 6 | camila.auditor@agend.ae | Camila Nunes | mila.png | 2026-02-15 09:30:00 | `NULL` | `$2b$12$adm6hash3344556677` | true | `NULL` | 5 |

---

### `NivelAcesso_Libera_Permissao`
| nivel_acesso_id (PK, FK) | permissao_id (PK, FK) |
| :---: | :---: |
| 1 | 1 |
| 2 | 1 |
| 2 | 2 |
| 2 | 3 |
| 3 | 1 |
| 3 | 2 |
| 3 | 3 |
| 3 | 4 |
| 3 | 5 |
| 3 | 6 |


----
## Domínio de Agenda
##### [Arquivo detalhado](./agenda.md)

### 1. Resumo para Apresentação

* **Objetivo do Domínio:** Organizar a rotina de cada cliente da plataforma **Agend.ae** em grandes grupos de atividades (como *Faculdade*, *Trabalho* ou *Estudos*), reunindo os quadros e as tarefas de cada grupo e definindo quando o acúmulo de tarefas vencidas deve gerar um alerta.
* **Entidades e Tipos do Domínio:**
  * **`Agenda`:** Única entidade persistida do domínio. Pertence a um `Cliente`, agrupa `Quadros` e guarda o limite de tarefas vencidas que dispara um `AlertaCumulativo`.
  * **`Banner`:** Classe abstrata que fornece os atributos visuais (`titulo`, `descricao`, `cor` e `imagem_capa`). Não vira tabela: seus atributos são replicados em `Agenda` (uma tabela por classe concreta).
  * **`StatusAgenda`:** Enumeração que define os valores aceitos pelo atributo `status` (`ATIVA` ou `ARQUIVADA`). Não vira tabela.
  * **`ObservadorAgenda`:** Interface do padrão *Observer* que avisa o sistema quando o limite de acúmulo é atingido. Representa comportamento, e não dado, por isso não é persistida.
* **Principais Relacionamentos:**
  * `Cliente` **(0,N)** $\leftrightarrow$ **(1,1)** `Agenda`: Um cliente pode ter zero ou várias agendas, e toda agenda pertence a exatamente um cliente.
  * `Agenda` **(1,N)** $\leftrightarrow$ **(1,1)** `Quadro`: Toda agenda nasce com pelo menos um quadro padrão, e todo quadro pertence a exatamente uma agenda.
  * `Agenda` **(0,N)** $\leftrightarrow$ **(1,1)** `AlertaCumulativo`: Uma agenda pode gerar zero ou vários alertas de acúmulo ao longo do tempo, e todo alerta cumulativo pertence a exatamente uma agenda.
* **Regras de Negócio e Integridade:**
  * **Valores Permitidos:** `status` aceita apenas `ATIVA` ou `ARQUIVADA` (padrão `ATIVA`), `limite_acumulo_alerta` deve ser maior que zero e `cor` deve estar em formato hexadecimal (ex.: `#1565C0`).
  * **Campos Opcionais:** Apenas `imagem_capa` e `data_atualizacao` aceitam valor nulo.
  * **Limite de Acúmulo:** Quando a quantidade de tarefas vencidas de uma agenda ativa atinge o seu `limite_acumulo_alerta`, o sistema registra um `AlertaCumulativo` para ela.
  * **Agenda Arquivada:** Com `status` = `ARQUIVADA`, a agenda fica somente leitura: seus quadros não podem ser alterados e novos alertas de acúmulo deixam de ser gerados até que ela seja reativada.
  * **Atributo Derivado:** O `progresso` (percentual de tarefas concluídas) existe apenas no DER (nível conceitual), sendo calculado em tempo de execução a partir das tarefas dos quadros da agenda.
  * **Exclusão em Cascata:** A exclusão de um `Cliente` remove as suas agendas, e a exclusão de uma `Agenda` remove os seus quadros (com as tarefas) e os seus alertas cumulativos (`ON DELETE CASCADE`).
* **Normalização:** O domínio atende às **1FN, 2FN e 3FN** (atributos atômicos, chave primária simples e dados do cliente obtidos apenas pela chave estrangeira `cliente_id`, sem dependências parciais ou transitivas).

---

### 2. Amostra Mínima de Dados

> *Nota: A tabela abaixo contém 5 tuplas, respeitando a chave primária, a chave estrangeira e as regras de negócio definidas no esquema relacional. Os valores de `cliente_id` referenciam a tabela `Cliente` (Domínio de Usuário), e os títulos e limites de acúmulo são coerentes com os registros de `AlertaCumulativo` (Domínio de Notificação). O atributo derivado `progresso` não é armazenado.*

## `Agenda`
> A agenda `3` foi arquivada em 2026-12-07, depois do último alerta cumulativo que recebeu (2026-12-06). A agenda `5` pertence ao cliente `4`, inativo desde 2026-02-20, e por isso não tem atualização posterior a essa data.

| id (PK) | cliente_id (FK) | titulo | descricao | cor | imagem_capa | status | limite_acumulo_alerta | data_criacao | data_atualizacao |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | 5 | Estágio | Relatórios e reuniões do estágio supervisionado | #00695C | capa_estagio.png | ATIVA | 4 | 2026-03-10 08:20:00 | 2026-11-28 17:45:00 |
| 2 | 1 | Projeto de Extensão | Oficinas do projeto de extensão na escola | #8E24AA | NULL | ATIVA | 3 | 2026-02-15 14:20:00 | 2026-10-05 11:20:00 |
| 3 | 2 | Viagem de férias | Reservas, documentos e roteiro | #0277BD | capa_viagem.jpg | ARQUIVADA | 2 | 2026-01-12 10:20:00 | 2026-12-07 10:05:00 |
| 4 | 3 | Faculdade | Disciplinas e trabalhos da graduação | #1565C0 | NULL | ATIVA | 5 | 2026-01-18 19:50:00 | 2026-10-08 22:10:00 |
| 5 | 4 | Leituras | Livros para ler ao longo do ano | #6D4C41 | NULL | ATIVA | 1 | 2026-02-10 12:00:00 | NULL |

----
## Domínio de Quadro e Tarefa
##### [Arquivo detalhado](./quadro_e_tarefa.md)

### 1. Resumo para Apresentação

* **Objetivo do Domínio:** Organizar as atividades de cada `Agenda` da plataforma **Agend.ae** em quadros (como *Backlog*, *A Fazer* ou *Concluído*), permitindo ao cliente ordenar, priorizar, definir prazos e acompanhar a conclusão das tarefas.
* **Entidades e Tipos do Domínio:**
  * **`Quadro`:** Pertence a uma `Agenda` e agrupa `Tarefas`, com uma ordem de exibição própria.
  * **`Tarefa`:** Pertence a um `Quadro` e registra ordem, prioridade, prazo e estado de conclusão.
  * **`Banner`:** Classe abstrata que fornece os atributos visuais (`titulo`, `descricao`, `cor` e `imagem_capa`). Não vira tabela: seus atributos são replicados em `Quadro` e `Tarefa`.
* **Principais Relacionamentos:**
  * `Agenda` **(1,N)** $\leftrightarrow$ **(1,1)** `Quadro`: Toda agenda possui pelo menos um quadro, e todo quadro pertence a exatamente uma agenda.
  * `Quadro` **(0,N)** $\leftrightarrow$ **(1,1)** `Tarefa`: Um quadro pode ter zero ou várias tarefas, e toda tarefa pertence a exatamente um quadro.
  * `Tarefa` **(0,1)** $\leftrightarrow$ **(1,1)** `AlertaNormal`: Uma tarefa pode gerar no máximo um alerta de atraso.
  * `Tarefa` **(0,1)** $\leftrightarrow$ **(1,1)** `Lembrete`: Uma tarefa pode possuir no máximo um lembrete antecipado.
* **Regras de Negócio e Integridade:**
  * **Valores Permitidos:** `prioridade` aceita apenas `BAIXA`, `MEDIA`, `ALTA` ou `CRITICA`, e `cor` deve estar em formato hexadecimal (ex.: `#3B82F6`).
  * **Ordem:** A `ordem` do quadro é única dentro de cada agenda.
  * **Campos Opcionais:** Apenas `imagem_capa` e `data_atualizacao` aceitam valor nulo.
  * **Agenda Arquivada:** Com a agenda em `status` = `ARQUIVADA`, seus quadros não podem ser alterados.
  * **Exclusão em Cascata:** A exclusão de uma `Agenda` remove os seus quadros, a de um `Quadro` remove as suas tarefas, e a de uma `Tarefa` remove o seu alerta e o seu lembrete (`ON DELETE CASCADE`).
* **Normalização:** O domínio atende às **1FN, 2FN e 3FN** (atributos atômicos, chaves primárias simples e dados da agenda obtidos pelas chaves estrangeiras, sem dependências parciais ou transitivas).

---

### 2. Amostra Mínima de Dados

> *Nota: As tabelas abaixo contêm 10 tuplas cada, respeitando as chaves primárias e estrangeiras. Os valores de `agenda_id` referenciam a tabela `Agenda` (Domínio de Agenda).*

## `Quadro`
| id (PK) | agenda_id (FK) | ordem | titulo | descricao | cor | imagem_capa | data_criacao | data_atualizacao |
| :---: | :---: | :---: | :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | 1 | 1 | Backlog | Tarefas mapeadas aguardando priorização | #6B7280 | capas/backlog.png | 2026-10-01 08:00:00 | NULL |
| 2 | 1 | 2 | A Fazer | Demandas selecionadas para a sprint atual | #3B82F6 | NULL | 2026-10-01 08:05:00 | 2026-10-05 14:20:00 |
| 3 | 1 | 3 | Em Andamento | Atividades atualmente em desenvolvimento | #F59E0B | NULL | 2026-10-01 08:10:00 | 2026-10-10 09:45:00 |
| 4 | 1 | 4 | Revisão | Tarefas aguardando code review ou homologação | #8B5CF6 | NULL | 2026-10-01 08:15:00 | 2026-10-12 16:30:00 |
| 5 | 1 | 5 | Concluído | Entregas finalizadas e validadas | #10B981 | capas/concluido.png | 2026-10-01 08:20:00 | 2026-10-15 18:00:00 |
| 6 | 2 | 6 | Ideias e Rascunhos | Anotações rápidas e planejamentos futuros | #EC4899 | NULL | 2026-11-02 10:00:00 | NULL |
| 7 | 2 | 7 | Estudos Semanais | Tópicos de arquitetura e banco de dados | #14B8A6 | NULL | 2026-11-03 11:30:00 | 2026-11-08 20:15:00 |
| 8 | 3 | 10 | Arquivados | Quadros antigos mantidos apenas para histórico | #6B7280 | NULL | 2026-11-04 17:00:00 | 2026-12-01 08:30:00 |
| 9 | 4 | 1 | Metas do Semestre | Objetivos e entregas acompanhados ao longo do semestre | #3B82F6 | NULL | 2026-10-20 09:00:00 | NULL |
| 10 | 5 | 1 | Pendências Iniciais | Atividades levantadas antes da inativação do cliente | #F97316 | NULL | 2026-02-12 10:00:00 | NULL |

---

## `Tarefa`
| id (PK) | quadro_id (FK) | ordem | titulo | descricao | cor | imagem_capa | prioridade | concluida | data_limite | data_criacao | data_atualizacao |
| :---: | :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- | :--- |
| 1 | 1 | 1 | Modelar banco de dados | Criar diagrama ER e script DDL inicial | #3B82F6 | NULL | ALTA | true | 2026-12-01 08:00:00 | 2026-10-01 09:00:00 | 2026-10-09 15:40:00 |
| 2 | 2 | 1 | Configurar autenticação JWT | Implementar login e refresh token na API | #EF4444 | capas/autenticacao.png | CRITICA | false | 2026-12-02 13:30:00 | 2026-10-02 10:15:00 | 2026-12-05 11:20:00 |
| 3 | 2 | 2 | Criar endpoints de Quadro | Desenvolver CRUD completo para quadros | #10B981 | NULL | ALTA | false | 2026-12-03 18:00:00 | 2026-10-02 10:30:00 | NULL |
| 4 | 3 | 1 | Integrar serviço de e-mail | Configurar envio de avisos de prazo | #F59E0B | NULL | MEDIA | false | 2026-12-05 09:00:00 | 2026-10-04 14:00:00 | 2026-12-06 16:10:00 |
| 5 | 3 | 2 | Ajustar responsividade | Corrigir quebra de layout em telas mobile | #8B5CF6 | NULL | BAIXA | false | 2026-12-07 19:00:00 | 2026-10-06 08:45:00 | 2026-12-01 10:00:00 |
| 6 | 4 | 1 | Validar exclusão em cascata | Testar remoção de Agenda e Quadro no banco | #EF4444 | NULL | CRITICA | false | 2026-12-08 18:00:00 | 2026-10-08 11:00:00 | 2026-12-07 09:30:00 |
| 7 | 5 | 1 | Documentar API no Swagger | Adicionar exemplos de requisição e resposta | #6B7280 | NULL | MEDIA | true | 2026-11-25 18:00:00 | 2026-10-10 15:20:00 | 2026-11-24 17:45:00 |
| 8 | 7 | 1 | Revisar índices compostos | Estudar otimização de consultas por `agenda_id` | #14B8A6 | NULL | MEDIA | true | 2026-11-30 20:00:00 | 2026-11-04 19:00:00 | 2026-11-29 21:15:00 |
| 9 | 8 | 1 | Comprar café e filtros | Repor estoque do escritório para a semana | #F97316 | NULL | BAIXA | true | 2026-11-07 12:00:00 | 2026-11-05 09:15:00 | 2026-11-06 18:30:00 |
| 10 | 6 | 1 | Aprovar artes da Black Friday | Revisar banners antes do disparo das campanhas | #EC4899 | NULL | ALTA | false | 2026-12-09 14:00:00 | 2026-11-11 10:00:00 | 2026-12-04 15:50:00 |

---

### 3. Consultas em Linguagem Natural

**Simples**
- Listar os quadros de uma agenda, na ordem definida.
- Listar as tarefas não concluídas com prioridade Alta ou Crítica.

**Por prazo**
- Listar as tarefas não concluídas que vencem nos próximos 7 dias.
- Listar as tarefas não concluídas com prazo anterior a hoje.
- Listar as tarefas concluídas criadas após 31/03/2017.

**Junções**
- Listar todas as tarefas de uma agenda, com o título do quadro de cada uma.
- Listar os quadros sem nenhuma tarefa.

**Agregações**
- Contar as tarefas pendentes de uma agenda por prioridade.
- Calcular o percentual de tarefas concluídas em cada quadro que possua tarefas.

---
 <br>

## Domínio de Histórico
##### [Arquivo detalhado](./notificacao.md)

### 1. Resumo para Apresentação

* **Objetivo do Domínio:** Arquivar de forma imutável as ações realizadas pelos atores da plataforma **Agend.ae**, mantendo históricos independentes para os usuários finais e para a equipe de gestão.
* **Tipos de Histórico:**
  * **`HCliente`:** Histórico de um `Cliente`, agrupando os logs (`LogCliente`) das suas ações no aplicativo.
  * **`HAdmin`:** Histórico de um `Admin`, agrupando os logs de auditoria (`LogAdmin`) das suas ações administrativas. Sobrevive à remoção do `Admin`.
* **Principais Relacionamentos:**
  * `Cliente` **(1,1)** $\leftrightarrow$ **(1,1)** `HCliente`: Todo cliente possui exatamente um histórico, e todo histórico pertence a exatamente um cliente.
  * `HCliente` **(1,1)** $\leftrightarrow$ **(0,N)** `LogCliente`: Um histórico de cliente pode existir sem logs, mas todo log pertence a exatamente um histórico.
  * `Admin` **(1,1)** $\leftrightarrow$ **(0,1)** `HAdmin`: Todo administrador possui exatamente um histórico, mas um histórico pode existir sem administrador (`Admin` removido).
  * `HAdmin` **(1,1)** $\leftrightarrow$ **(0,N)** `LogAdmin`: Um histórico de administrador pode existir sem logs, mas todo log pertence a exatamente um histórico.
* **Regras de Negócio e Integridade:**
  * **Imutabilidade:** Logs são append-only. A aplicação só cria e consulta logs, nunca altera nem exclui.
  * **Exclusão de `Cliente`:** Remove em cascata o `HCliente` e seus `LogCliente` (`ON DELETE CASCADE`).
  * **Exclusão de `Admin`:** Preserva o `HAdmin`, e `admin_id` passa a nulo (`ON DELETE SET NULL`). Os logs nunca são removidos em cascata (`ON DELETE RESTRICT`).
  * **Unicidade:** `cliente_id` em `HCliente` e `admin_id` em `HAdmin` são únicos, garantindo o 1:1.
  * **Atributo Derivado:** `admin_existe` existe apenas no DER (nível conceitual), sendo calculado a partir de `admin_id` (`admin_id` nulo = `Admin` removido).
  * **Controle de Acesso:** Apenas `Admins` com nível ANALISTA ou superior (permissão `historico.consultar_por_id`) consultam `HAdmin` e `LogAdmin`.
* **Normalização:** O domínio atende às **1FN, 2FN e 3FN** (atributos atômicos, chaves primárias simples e ausência de dependências parciais ou transitivas).

---

### 2. Amostra Mínima de Dados

> *Nota: Todas as tabelas abaixo contêm entre 5 e 10 tuplas, respeitando as chaves primárias, estrangeiras e restrições de unicidade definidas no esquema relacional. `Cliente` e `Admin` pertencem ao domínio de Usuário (apenas `id` e `email` são mostrados). Os atributos de `LogCliente` e `LogAdmin` são ilustrativos, pois ainda não foram definidos no modelo.*

---

## `HCliente`
| id (PK) | cliente_id (FK) | criado_em | ultima_edicao |
| :---: | :---: | :--- | :--- |
| 1 | 1 | 2026-01-10 08:30:00 | 2026-02-15 14:20:00 |
| 2 | 2 | 2026-01-12 10:15:00 | 2026-01-12 10:30:00 |
| 3 | 3 | 2026-01-18 19:45:00 | 2026-03-01 09:10:00 |
| 4 | 4 | 2026-02-02 11:00:00 | 2026-02-20 16:40:00 |
| 5 | 5 | 2026-02-14 15:22:00 | NULL |
| 6 | 6 | 2026-03-05 09:05:00 | 2026-03-10 18:00:00 |

---

## `HAdmin`
> Os históricos `7` e `8` pertencem a Admins já removidos (`admin_id` nulo, ou seja, `admin_existe` derivado = falso).

| id (PK) | admin_id (FK) | criado_em | ultima_edicao |
| :---: | :---: | :--- | :--- |
| 1 | 1 | 2025-11-01 09:00:00 | 2026-03-01 15:00:00 |
| 2 | 2 | 2025-11-15 10:30:00 | 2026-02-20 16:40:00 |
| 3 | 3 | 2025-12-01 14:00:00 | 2026-03-14 09:10:00 |
| 4 | 4 | 2026-01-20 08:45:00 | 2026-03-12 15:55:00 |
| 5 | 5 | 2026-02-01 13:10:00 | NULL |
| 6 | 6 | 2026-02-15 09:30:00 | NULL |
| 7 | NULL | 2025-10-01 08:00:00 | 2025-12-01 14:00:00 |
| 8 | NULL | 2025-10-15 08:00:00 | 2026-01-25 10:00:00 |

---
## Domínio de Aviso (Agend.ae)

### Resumo

- **Objetivo do Domínio:** Gerenciar o disparo, o armazenamento e o acompanhamento de comunicações automáticas e programadas enviadas aos usuários finais (`Cliente`) e à equipe administrativa (`Admin`) da plataforma **Agend.ae**, garantindo avisos proativos sobre prazos, atrasos, acúmulo de tarefas vencidas e auditoria de ações críticas.
- **Tipos de Aviso (Entidades Concretas):**
  - **`AlertaNormal`:** Aviso automático individual gerado quando uma `Tarefa` ultrapassa o prazo estipulado sem conclusão.
  - **`AlertaCumulativo`:** Aviso automático disparado quando o volume de tarefas vencidas de uma `Agenda` atinge o limite configurado pelo cliente (`limite_acumulo_alerta`).
  - **`Lembrete`:** Aviso personalizado programado pelo próprio cliente com antecedência de `1` a `24` horas antes do vencimento de uma `Tarefa`.
  - **`AlertaMonitoramento`:** Regra de vigilância configurada previamente para acompanhar a execução de uma `Permissao` administrativa sensível e vincular os administradores inscritos.
  - **`MensagemMonitoramento`:** Entidade fraca vinculada ao `AlertaMonitoramento` (identificada pela chave composta `(alerta_monitoramento_id, log_id)`), responsável por registrar cada disparo ocorrido sempre que uma permissão monitorada é executada e auditada no `LogAdmin`.
- **Principais Relacionamentos (Notação DER `(mín, máx)`):**
  - `Tarefa` **(0,1)** $\leftrightarrow$ **(1,1)** `AlertaNormal`: Uma tarefa pode gerar no máximo um alerta de atraso, e todo alerta normal pertence a uma única tarefa.
  - `Agenda` **(0,N)** $\leftrightarrow$ **(1,1)** `AlertaCumulativo`: Uma agenda pode acumular vários alertas cumulativos ao longo do tempo, e todo alerta cumulativo pertence a uma única agenda.
  - `Tarefa` **(0,1)** $\leftrightarrow$ **(1,1)** `Lembrete`: Uma tarefa pode possuir no máximo um lembrete antecipado, e todo lembrete pertence a uma única tarefa.
  - `Permissao` **(0,1)** $\leftrightarrow$ **(1,1)** `AlertaMonitoramento`: Uma permissão pode possuir no máximo uma regra de monitoramento, e cada alerta de monitoramento vigia uma única permissão.
  - `Admin` **(0,N)** $\leftrightarrow$ **(0,N)** `AlertaMonitoramento`: Relacionamento muitos-para-muitos resolvido no modelo relacional pela tabela associativa `Admin_AlertaMonitoramento`, definindo quais administradores estão inscritos para receber os avisos de cada monitoramento.
  - `AlertaMonitoramento` **(0,N)** $\leftrightarrow$ **(1,1)** `MensagemMonitoramento`: Relacionamento identificador em que uma regra de monitoramento dispara zero ou várias mensagens ao longo do tempo, e cada mensagem pertence obrigatoriamente a um alerta pai.
  - `LogAdmin` **(0,1)** $\leftrightarrow$ **(1,1)** `MensagemMonitoramento`: Cada registro de auditoria pode originar no máximo uma mensagem de monitoramento, compondo sua chave primária `(alerta_monitoramento_id, log_id)`.
  - `Admin` **(0,N)** $\leftrightarrow$ **(0,N)** `MensagemMonitoramento`: Relacionamento muitos-para-muitos resolvido pela tabela associativa `Admin_MensagemMonitoramento`, armazenando o indicador individual de leitura (`lida`) por administrador.
- **Regras de Negócio e Integridade:**
  - **Materialização Concreta:** As abstrações da camada de aplicação (`Aviso` e `Alerta`) foram materializadas diretamente nas entidades concretas para evitar tabelas genéricas vazias e colunas nulas.
  - **Unicidade de Vínculos `1:0..1`:** As chaves estrangeiras `tarefa_id` (em `AlertaNormal` e `Lembrete`), `permissao_id` (em `AlertaMonitoramento`) e `log_id` (em `MensagemMonitoramento`) possuem restrição `UNIQUE`, impedindo duplicidade de registros para o mesmo evento ou configuração.
  - **Janela de Antecedência (`Lembrete`):** O atributo `antecedencia_horas` admite apenas valores inteiros no intervalo de `1` a `24` horas antes do horário da tarefa.
  - **Dependência de Existência e Cascata:** A exclusão de uma `Tarefa`, `Agenda` ou `AlertaMonitoramento` propaga-se em cascata (`ON DELETE CASCADE`) para seus dependentes, garantindo que nenhuma `MensagemMonitoramento` exista sem a regra de monitoramento pai.
  - **Normalização:** O domínio atende integralmente às **1FN, 2FN e 3FN** (atributos atômicos, ausência de dependências parciais nas tabelas de chave composta `Admin_AlertaMonitoramento`, `MensagemMonitoramento` e `Admin_MensagemMonitoramento`, e eliminação de dependências transitivas).

### Amostra Mínima de Dados

### `AlertaNormal`
| id (PK) | tarefa_id (FK) | data_envio | mensagem | lida | prioridade |
| :---: | :---: | :--- | :--- | :---: | :---: |
| 1 | 6 | 2026-12-08 18:05:00 | A tarefa "Validar exclusão em cascata" ultrapassou o prazo estabelecido. | false | CRITICA |
| 2 | 2 | 2026-12-10 12:05:00 | A tarefa "Configurar autenticação JWT" está atrasada. | true | CRITICA |
| 3 | 3 | 2026-12-12 18:15:00 | A tarefa "Criar endpoints de Quadro" venceu sem confirmação. | false | ALTA |
| 4 | 4 | 2026-12-15 17:10:00 | A tarefa "Integrar serviço de e-mail" passou do horário limite. | true | MEDIA |
| 5 | 5 | 2026-12-21 00:05:00 | A tarefa "Ajustar responsividade" expirou. | false | BAIXA |

---

### `AlertaCumulativo`
| id (PK) | agenda_id (FK) | data_envio | mensagem | lida | prioridade | total_tarefas_acumuladas |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | 1 | 2026-12-01 12:00:00 | Sua agenda "Estágio" atingiu o limite de 4 tarefas pendentes. | false | ALTA | 5 |
| 2 | 2 | 2026-12-02 16:45:00 | Sua agenda "Projeto de Extensão" acumulou 4 tarefas pendentes. | true | MEDIA | 4 |
| 3 | 1 | 2026-12-04 08:30:00 | Sua agenda "Estágio" atingiu novamente o acúmulo de 6 tarefas. | false | ALTA | 6 |
| 4 | 3 | 2026-12-06 11:20:00 | Sua agenda "Viagem de férias" atingiu o limite de 2 tarefas pendentes. | true | BAIXA | 3 |
| 5 | 4 | 2026-12-08 09:10:00 | Sua agenda "Faculdade" acumulou 5 tarefas pendentes. | false | MEDIA | 5 |

---

### `Lembrete`
| id (PK) | tarefa_id (FK) | antecedencia_horas | data_envio | mensagem |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1 | 2 | 2026-10-10 16:00:00 | Lembrete: faltam 2 horas para "Modelar banco de dados". |
| 2 | 2 | 1 | 2026-12-10 11:00:00 | Lembrete: falta 1 hora para "Configurar autenticação JWT". |
| 3 | 3 | 24 | 2026-12-11 18:00:00 | Lembrete: falta 1 dia para "Criar endpoints de Quadro". |
| 4 | 4 | 6 | 2026-12-15 11:00:00 | Lembrete: faltam 6 horas para "Integrar serviço de e-mail". |
| 5 | 5 | 12 | 2026-12-20 11:59:00 | Lembrete: faltam 12 horas para "Ajustar responsividade". |

---

### `AlertaMonitoramento`
| id (PK) | permissao_id (FK) | data_envio | mensagem | lida | prioridade |
| :---: | :---: | :--- | :--- | :---: | :---: |
| 1 | 4 | 2026-11-20 10:00:00 | Monitoramento ativo para execução de admin.suspender. | false | ALTA |
| 2 | 3 | 2026-11-20 10:05:00 | Monitoramento ativo para execução de cliente.inativar. | false | ALTA |
| 3 | 6 | 2026-11-21 14:20:00 | Monitoramento ativo para execução de permissao.gerenciar. | true | MEDIA |
| 4 | 2 | 2026-11-22 09:40:00 | Monitoramento ativo para execução de historico.consultar_por_id. | true | BAIXA |
| 5 | 5 | 2026-11-25 17:10:00 | Monitoramento ativo para execução de admin.criar. | false | ALTA |

---

### `Admin_AlertaMonitoramento`
| admin_id (PK, FK) | alerta_monitoramento_id (PK, FK) |
| :---: | :---: |
| 1 | 1 |
| 1 | 2 |
| 2 | 1 |
| 2 | 3 |
| 3 | 5 |

---

### `MensagemMonitoramento`
| id (PK) | alerta_monitoramento_id (FK) | log_id (FK) | data_envio | mensagem |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1 | 6 | 2026-12-02 11:15:00 | DISPARO: O administrador ID 1 executou admin.suspender. |
| 2 | 2 | 7 | 2026-12-03 15:40:00 | DISPARO: O administrador ID 2 executou cliente.inativar no cliente ID 4. |
| 3 | 1 | 8 | 2026-12-05 09:22:00 | DISPARO: Nova execução de admin.suspender registrada pelo admin ID 3. |
| 4 | 3 | 9 | 2026-12-06 16:05:00 | DISPARO: Execução de permissao.gerenciar detectada pelo admin ID 1. |
| 5 | 5 | 10 | 2026-12-08 10:50:00 | DISPARO: Execução de admin.criar realizada e auditada pelo admin ID 1. |


# Domínio de Log (Agend.ae)


[Arquivo detalhado:](./log.md)

## 1. Resumo para Apresentação

* **Objetivo do Domínio:** Registrar, organizar e preservar eventos do sistema para fins de auditoria, rastreabilidade e segurança na plataforma **Agend.ae**, separando os registros de ações dos clientes das ações administrativas.

* **Estrutura de Especialização (`LOG`):** A classe abstrata `LOG` centraliza os atributos comuns de auditoria (`data_hora`, `acao`, `descricao`, `ip_origem`, `status_sucesso`, `severidade`) e possui especialização **total e disjunta** em dois subtipos concretos:

  * **`LOG_CLIENTE`:** Registra ações realizadas pelos clientes, identificando a entidade afetada (ex.: agenda, quadro, tarefa) e o ID do registro.

  * **`LOG_ADMIN`:** Registra ações administrativas, armazenando o contexto de segurança no momento da operação (`id_admin`, `nivel_acesso_nome`, `permissao_chave` e `alvo_id`).

* **Integração com Históricos:** Os registros de `LOG_CLIENTE` e `LOG_ADMIN` são vinculados respectivamente aos históricos `H_CLIENTE` e `H_ADMIN` (modelados externamente), mantendo a rastreabilidade sem acoplamento direto por e-mail.

* **Principais Relacionamentos:**

  * `H_CLIENTE` **(0,N)** $\leftrightarrow$ **(1,1)** `LOG_CLIENTE`: Cada log de cliente pertence obrigatoriamente a um único histórico de cliente.

  * `H_ADMIN` **(0,N)** $\leftrightarrow$ **(1,1)** `LOG_ADMIN`: Cada log administrativo pertence obrigatoriamente a um único histórico administrativo.

* **Regras de Negócio e Integridade:**

  * **Imutabilidade e Timestamp Automático:** Registros de log não podem ser editados manualmente e têm `data_hora` gerada automaticamente em UTC.

  * **Identificação por ID (sem e-mail):** Para evitar inconsistências caso o usuário altere seu e-mail, os logs referenciam apenas os IDs das entidades.

  * **Políticas de Retenção Distintas:** A exclusão de um cliente remove em cascata seus registros em `LOG_CLIENTE`. Já os registros de `LOG_ADMIN` são preservados mesmo após a inativação ou remoção do administrador.

  * **Normalização:** O domínio atende às **1FN, 2FN e 3FN** (atributos atômicos, chaves primárias simples e ausência de dependências parciais ou transitivas).

## 2. Amostra Mínima de Dados

> *Nota: As tabelas abaixo contêm 5 tuplas cada, representando os subtipos concretos `LOG_CLIENTE` e `LOG_ADMIN` com os atributos herdados da classe abstrata `LOG`, mantendo conformidade com os IDs, datas, níveis de acesso e permissões do Domínio de Usuário.*

## `LOG_CLIENTE`

| id (PK) | h_cliente_id (FK) | data_hora | acao | descricao | ip_origem | status_sucesso | severidade | entidade_afetada | entidade_id |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| 1 | 1 | 2026-02-15 14:20:00 | `AGENDA_CRIAR` | Cliente criou nova agenda pessoal "Estudos 2026". | `187.45.120.14` | true | `INFO` | `AGENDA` | 101 |
| 2 | 2 | 2026-02-18 10:30:00 | `QUADRO_CRIAR` | Cliente criou quadro "Projeto Banco de Dados". | `177.92.18.203` | true | `INFO` | `QUADRO` | 201 |
| 3 | 3 | 2026-03-01 09:10:00 | `TAREFA_CRIAR` | Cliente cadastrou tarefa "Modelar DER" com prioridade alta. | `200.148.90.55` | true | `INFO` | `TAREFA` | 305 |
| 4 | 4 | 2026-03-04 16:45:00 | `TAREFA_ATUALIZAR` | Falha ao atualizar prazo de tarefa inexistente ou sem permissão. | `191.33.210.88` | false | `AVISO` | `TAREFA` | 310 |
| 5 | 5 | 2026-03-10 18:00:00 | `TAREFA_ATUALIZAR` | Cliente atualizou o prazo de conclusão da tarefa. | `179.110.42.19` | true | `INFO` | `TAREFA` | 312 |

---

## `LOG_ADMIN`

| id (PK) | h_admin_id (FK) | id_admin | data_hora | acao | descricao | ip_origem | status_sucesso | severidade | nivel_acesso_nome | permissao_chave | alvo_id |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| 6 | 1 | 1 | 2026-02-15 09:30:00 | `ADMIN_CRIAR` | Cadastro de novo administrador com perfil AUDITOR. | `10.0.1.15` | true | `ALTA` | `MASTER` | `admin.criar` | 6 |
| 7 | 2 | 2 | 2026-02-20 16:40:00 | `CLIENTE_INATIVAR` | Conta de cliente inativada por violação dos termos de uso. | `10.0.1.22` | true | `ALTA` | `ANALISTA` | `cliente.inativar` | 4 |
| 8 | 6 | 1 | 2026-03-01 15:00:00 | `ADMIN_SUSPENDER` | Acesso do administrador suspenso e conta inativada. | `10.0.1.15` | true | `CRITICA` | `MASTER` | `admin.suspender` | 5 |
| 9 | 4 | 4 | 2026-03-12 16:00:00 | `ADMIN_SUSPENDER` | Tentativa negada de suspender administrador sem permissão adequada. | `10.0.1.40` | false | `ALERTA` | `LEITOR` | `admin.suspender` | 3 |
| 10 | 3 | 3 | 2026-03-14 09:15:00 | `HISTORICO_CONSULTAR` | Consulta ao histórico de auditoria do cliente ID 4. | `10.0.1.28` | true | `INFO` | `ANALISTA` | `historico.consultar_por_id` | 4 |
