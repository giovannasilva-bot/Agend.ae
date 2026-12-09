# Modelagem do Banco de Dados

Este arquivo apresenta a modelagem do banco de dados do projeto, descrevendo todas as entidades do sistema, suas particularidades, relacionamentos e restrições de integridade. Reúne também o diagrama entidade-relacionamento, o esquema relacional completo, a análise de normalização e exemplos de consultas em linguagem natural.

---
<br>

# Entidades

<br>

<!-- Encaixem a modelagem de vocês neste arquivo -->

## Domínio de Usuário (Agend.ae)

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
| 1 | ana.silva@email.com | Ana Clara Silva | `https://cdn.agend.ae/av/1.png` | 2026-01-10 08:30:00 | 2026-02-15 14:20:00 | `$2b$10$a1b2c3d4e5f6g7h8i9j0` | true | 1998-05-14 |
| 2 | bruno.souza@email.com | Bruno Souza | `NULL` | 2026-01-12 10:15:00 | `NULL` | `$2b$10$k1l2m3n4o5p6q7r8s9t0` | true | 1995-11-22 |
| 3 | carla.mendes@email.com | Carla Mendes | `https://cdn.agend.ae/av/3.png` | 2026-01-18 19:45:00 | 2026-03-01 09:10:00 | `$2b$10$u1v2w3x4y5z6a7b8c9d0` | true | 2001-03-08 |
| 4 | diego.lima@email.com | Diego Lima | `NULL` | 2026-02-02 11:00:00 | 2026-02-20 16:40:00 | `$2b$10$e1f2g3h4i5j6k7l8m9n0` | false | 1990-07-30 |
| 5 | eduarda.rocha@email.com | Eduarda Rocha | `https://cdn.agend.ae/av/5.png` | 2026-02-14 15:22:00 | `NULL` | `$2b$10$o1p2q3r4s5t6u7v8w9x0` | true | 2003-09-19 |
| 6 | felipe.costa@email.com | Felipe Costa | `https://cdn.agend.ae/av/6.png` | 2026-03-05 09:05:00 | 2026-03-10 18:00:00 | `$2b$10$y1z2a3b4c5d6e7f8g9h0` | true | 1987-12-03 |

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
| 1 | marcos.master@agend.ae | Marcos Oliveira | `https://cdn.agend.ae/adm/1.png` | 2025-11-01 09:00:00 | 2026-01-05 10:00:00 | `$2b$12$adm1hash9988776655` | true | 2026-03-15 14:30:00 | 3 |
| 2 | juliana.analista@agend.ae | Juliana Ferreira | `https://cdn.agend.ae/adm/2.png` | 2025-11-15 10:30:00 | `NULL` | `$2b$12$adm2hash1122334455` | true | 2026-03-14 17:45:00 | 2 |
| 3 | rafael.analista@agend.ae | Rafael Santos | `NULL` | 2025-12-01 14:00:00 | 2026-02-10 11:20:00 | `$2b$12$adm3hash6677889900` | true | 2026-03-14 09:15:00 | 2 |
| 4 | beatriz.leitor@agend.ae | Beatriz Almeida | `https://cdn.agend.ae/adm/4.png` | 2026-01-20 08:45:00 | `NULL` | `$2b$12$adm4hash5544332211` | true | 2026-03-12 16:00:00 | 1 |
| 5 | lucas.suporte@agend.ae | Lucas Pereira | `NULL` | 2026-02-01 13:10:00 | 2026-03-01 15:00:00 | `$2b$12$adm5hash0099887766` | false | 2026-02-28 18:20:00 | 4 |
| 6 | camila.auditor@agend.ae | Camila Nunes | `https://cdn.agend.ae/adm/6.png` | 2026-02-15 09:30:00 | `NULL` | `$2b$12$adm6hash3344556677` | true | `NULL` | 5 |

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
## Quadro e Tarefa

**Visão geral**
Os Quadros organizam as Tarefas dentro de uma Agenda. Cada Agenda tem um ou mais Quadros, e cada Quadro tem zero ou várias Tarefas.

**Quadro**
Possui título, ordem e datas de criação e atualização. A ordem é única dentro de cada Agenda.

**Tarefa**
Possui título, descrição, cor, ordem, prazo e estado de conclusão. A prioridade pode ser Baixa, Média, Alta ou Crítica

**Integridade**
Chaves primárias identificam os registros e chaves estrangeiras os relacionam. As exclusões ocorrem em cascata.

---
## Consultas em Linguagem Natural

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
## Amostra mínima de dados

### Relação: `Quadro`

| id | agenda\_id | ordem | titulo | descricao | data\_criacao | data\_atualizacao |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 101 | 1 | Backlog | Tarefas mapeadas aguardando priorização | 2026-10-01 08:00:00 | 2026-10-01 08:00:00 |
| 2 | 101 | 2 | A Fazer | Demandas selecionadas para a sprint atual | 2026-10-01 08:05:00 | 2026-10-05 14:20:00 |
| 3 | 101 | 3 | Em Andamento | Atividades atualmente em desenvolvimento | 2026-10-01 08:10:00 | 2026-10-10 09:45:00 |
| 4 | 101 | 4 | Revisão | Tarefas aguardando code review ou homologação | 2026-10-01 08:15:00 | 2026-10-12 16:30:00 |
| 5 | 101 | 5 | Concluído | Entregas finalizadas e validadas | 2026-10-01 08:20:00 | 2026-10-15 18:00:00 |
| 6 | 102 | 6 | Ideias e Rascunhos | Anotações rápidas e planejamentos futuros | 2026-11-02 10:00:00 | 2026-11-02 10:00:00 |
| 7 | 102 | 7 | Estudos Semanais | Tópicos de arquitetura e banco de dados | 2026-11-03 11:30:00 | 2026-11-08 20:15:00 |
| 8 | 103 | 10 | Arquivados | Quadros antigos mantidos apenas para histórico | 2026-11-12 17:00:00 | 2026-12-01 08:30:00 |

---

### Relação: `Tarefa`

| id | quadro_id | ordem | titulo | descricao | cor | prioridade | concluida | data_limite | data_criacao | data_atualizacao |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 | 1 | Modelar banco de dados | Criar diagrama ER e script DDL inicial | #3B82F6 | ALTA | true | 2026-10-10 18:00:00 | 2026-10-01 09:00:00 | 2026-10-09 15:40:00 |
| 2 | 2 | 1 | Configurar autenticação JWT | Implementar login e refresh token na API | #EF4444 | CRITICA | false | 2026-12-10 12:00:00 | 2026-10-02 10:15:00 | 2026-12-05 11:20:00 |
| 3 | 2 | 2 | Criar endpoints de Quadro | Desenvolver CRUD completo para quadros | #10B981 | ALTA | false | 2026-12-12 18:00:00 | 2026-10-02 10:30:00 | 2026-10-02 10:30:00 |
| 4 | 3 | 1 | Integrar serviço de e-mail | Configurar envio de notificações de prazo | #F59E0B | MEDIA | false | 2026-12-15 17:00:00 | 2026-10-04 14:00:00 | 2026-12-06 16:10:00 |
| 5 | 3 | 2 | Ajustar responsividade | Corrigir quebra de layout em telas mobile | #8B5CF6 | BAIXA | false | 2026-12-20 23:59:00 | 2026-10-06 08:45:00 | 2026-12-01 10:00:00 |
| 6 | 4 | 1 | Validar exclusão em cascata | Testar remoção de Agenda e Quadro no banco | #EF4444 | CRITICA | false | 2026-12-08 18:00:00 | 2026-10-08 11:00:00 | 2026-12-07 09:30:00 |
| 7 | 5 | 1 | Documentar API no Swagger | Adicionar exemplos de requisição e resposta | #6B7280 | MEDIA | true | 2026-11-25 18:00:00 | 2026-10-10 15:20:00 | 2026-11-24 17:45:00 |
| 8 | 7 | 1 | Revisar índices compostos | Estudar otimização de consultas por `agenda_id` | #14B8A6 | MEDIA | true | 2026-11-30 20:00:00 | 2026-11-04 19:00:00 | 2026-11-29 21:15:00 |
| 9 | 8 | 1 | Comprar café e filtros | Repor estoque do escritório para a semana | #F97316 | BAIXA | true | 2026-11-07 12:00:00 | 2026-11-05 09:15:00 | 2026-11-06 18:30:00 |
| 10 | 9 | 1 | Aprovar artes da Black Friday | Revisar banners antes do disparo das campanhas | #EC4899 | ALTA | false | 2026-12-09 14:00:00 | 2026-11-11 10:00:00 | 2026-12-04 15:50:00 |

---
 <br>

## Domínio de Histórico 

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

## `Cliente` (Referência — Domínio de Usuário)
| id | email |
| :---: | :--- |
| 1 | ana.silva@email.com |
| 2 | bruno.souza@email.com |
| 3 | carla.mendes@email.com |
| 4 | diego.lima@email.com |
| 5 | eduarda.rocha@email.com |
| 6 | felipe.costa@email.com |

---

## `Admin` (Referência — Domínio de Usuário)
| id | email |
| :---: | :--- |
| 1 | marcos.master@agend.ae |
| 2 | juliana.analista@agend.ae |
| 3 | rafael.analista@agend.ae |
| 4 | beatriz.leitor@agend.ae |
| 5 | lucas.suporte@agend.ae |
| 6 | camila.auditor@agend.ae |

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

## `LogCliente`
| id (PK) | hcliente_id (FK) | acao | data_hora |
| :---: | :---: | :--- | :--- |
| 1 | 1 | CRIAR_AGENDA | 2026-01-10 09:00:00 |
| 2 | 1 | EDITAR_PERFIL | 2026-02-15 14:20:00 |
| 3 | 2 | CRIAR_TAREFA | 2026-01-12 10:30:00 |
| 4 | 3 | CRIAR_QUADRO | 2026-01-18 20:00:00 |
| 5 | 3 | EDITAR_PERFIL | 2026-03-01 09:10:00 |
| 6 | 4 | CONTA_INATIVADA | 2026-02-20 16:40:00 |
| 7 | 6 | CRIAR_LEMBRETE | 2026-03-05 09:30:00 |
| 8 | 6 | EDITAR_PERFIL | 2026-03-10 18:00:00 |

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

## `LogAdmin`
> `admin_email` e `nivel_acesso_nome` são cópias do momento do evento, para que o log continue legível se o Admin for removido ou o nível de acesso mudar.

| id (PK) | hadmin_id (FK) | admin_email | nivel_acesso_nome | permissao_chave | data_hora |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | 1 | marcos.master@agend.ae | MASTER | `admin.criar` | 2026-02-01 13:10:00 |
| 2 | 1 | marcos.master@agend.ae | MASTER | `admin.criar` | 2026-02-15 09:30:00 |
| 3 | 1 | marcos.master@agend.ae | MASTER | `admin.suspender` | 2026-03-01 15:00:00 |
| 4 | 2 | juliana.analista@agend.ae | ANALISTA | `cliente.inativar` | 2026-02-20 16:40:00 |
| 5 | 3 | rafael.analista@agend.ae | ANALISTA | `historico.consultar_por_id` | 2026-03-14 09:10:00 |
| 6 | 4 | beatriz.leitor@agend.ae | LEITOR | `metricas.visualizar` | 2026-03-12 15:55:00 |
| 7 | 7 | ex.master@agend.ae | MASTER | `admin.criar` | 2025-12-01 14:00:00 |
| 8 | 8 | ex.analista@agend.ae | ANALISTA | `cliente.inativar` | 2026-01-25 10:00:00 |
