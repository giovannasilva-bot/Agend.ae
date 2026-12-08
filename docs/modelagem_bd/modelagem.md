# Modelagem do Banco de Dados

Este arquivo apresenta a modelagem do banco de dados do projeto, descrevendo todas as entidades do sistema, suas particularidades, relacionamentos e restrições de integridade. Reúne também o diagrama entidade-relacionamento, o esquema relacional completo, a análise de normalização e exemplos de consultas em linguagem natural.

---
# Entidades

<!-- Encaixem a modelagem de vocês neste arquivo -->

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