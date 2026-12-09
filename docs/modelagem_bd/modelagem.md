# Modelagem do Banco de Dados

Este arquivo apresenta a modelagem do banco de dados do projeto, descrevendo todas as entidades do sistema, suas particularidades, relacionamentos e restrições de integridade. Reúne também o diagrama entidade-relacionamento, o esquema relacional completo, a análise de normalização e exemplos de consultas em linguagem natural.

---

<br>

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
| **RF10** | O sistema deve disparar alertas automáticos sempre a quantidade de tarefas atrasadas ultrapassar o limite definido pela agenda |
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
> A agenda `3` foi arquivada em 2026-12-06, depois do último alerta cumulativo que recebeu. A agenda `5` pertence ao cliente `4`, inativo desde 2026-02-20, e por isso não tem atualização posterior a essa data.

| id (PK) | cliente_id (FK) | titulo | descricao | cor | imagem_capa | status | limite_acumulo_alerta | data_criacao | data_atualizacao |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | 5 | Faculdade UFCA | Disciplinas e trabalhos da graduação | #00695C | capa_faculdade.png | ATIVA | 2 | 2026-03-10 08:20:00 | 2026-11-28 17:45:00 |
| 2 | 1 | Trabalho Easy Math | Demandas e reuniões da equipe | #8E24AA | NULL | ATIVA | 3 | 2026-01-10 09:00:00 | 2026-10-05 11:20:00 |
| 3 | 2 | Estudos Pessoais | Cursos e leituras técnicas fora da faculdade | #0277BD | capa_estudos.jpg | ARQUIVADA | 2 | 2026-01-12 10:20:00 | 2026-12-06 10:05:00 |
| 4 | 3 | Projeto Agend.ae | Desenvolvimento do aplicativo Agend.ae | #1565C0 | NULL | ATIVA | 5 | 2026-01-18 19:50:00 | 2026-10-08 22:10:00 |
| 5 | 4 | Leituras | Livros para ler ao longo do ano | #6D4C41 | NULL | ATIVA | 1 | 2026-02-10 12:00:00 | NULL |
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

## `Quadro`
| id (PK) | agenda_id (FK) | ordem | titulo | descricao | data_criacao | data_atualizacao |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | 1 | 1 | Backlog | Tarefas mapeadas aguardando priorização | 2026-10-01 08:00:00 | 2026-10-01 08:00:00 |
| 2 | 1 | 2 | A Fazer | Demandas selecionadas para a sprint atual | 2026-10-01 08:05:00 | 2026-10-05 14:20:00 |
| 3 | 1 | 3 | Em Andamento | Atividades atualmente em desenvolvimento | 2026-10-01 08:10:00 | 2026-10-10 09:45:00 |
| 4 | 1 | 4 | Revisão | Tarefas aguardando code review ou homologação | 2026-10-01 08:15:00 | 2026-10-12 16:30:00 |
| 5 | 1 | 5 | Concluído | Entregas finalizadas e validadas | 2026-10-01 08:20:00 | 2026-10-15 18:00:00 |
| 6 | 2 | 6 | Ideias e Rascunhos | Anotações rápidas e planejamentos futuros | 2026-11-02 10:00:00 | 2026-11-02 10:00:00 |
| 7 | 2 | 7 | Estudos Semanais | Tópicos de arquitetura e banco de dados | 2026-11-03 11:30:00 | 2026-11-08 20:15:00 |
| 8 | 3 | 10 | Arquivados | Quadros antigos mantidos apenas para histórico | 2026-11-12 17:00:00 | 2026-12-01 08:30:00 |

---

## `Tarefa`
| id (PK) | quadro_id (FK) | ordem | titulo | descricao | cor | prioridade | concluida | data_limite | data_criacao | data_atualizacao |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | 1 | 1 | Modelar banco de dados | Criar diagrama ER e script DDL inicial | #3B82F6 | ALTA | true | 2026-12-01 08:00:00 | 2026-10-01 09:00:00 | 2026-10-09 15:40:00 |
| 2 | 2 | 1 | Configurar autenticação JWT | Implementar login e refresh token na API | #EF4444 | CRITICA | false | 2026-12-02 13:30:00 | 2026-10-02 10:15:00 | 2026-12-05 11:20:00 |
| 3 | 2 | 2 | Criar endpoints de Quadro | Desenvolver CRUD completo para quadros | #10B981 | ALTA | false | 2026-12-03 18:00:00 | 2026-10-02 10:30:00 | 2026-10-02 10:30:00 |
| 4 | 3 | 1 | Integrar serviço de e-mail | Configurar envio de notificações de prazo | #F59E0B | MEDIA | false | 2026-12-05 09:00:00 | 2026-10-04 14:00:00 | 2026-12-06 16:10:00 |
| 5 | 3 | 2 | Ajustar responsividade | Corrigir quebra de layout em telas mobile | #8B5CF6 | BAIXA | false | 2026-12-07 19:00:00 | 2026-10-06 08:45:00 | 2026-12-01 10:00:00 |
| 6 | 4 | 1 | Validar exclusão em cascata | Testar remoção de Agenda e Quadro no banco | #EF4444 | CRITICA | false | 2026-12-08 18:00:00 | 2026-10-08 11:00:00 | 2026-12-07 09:30:00 |
| 7 | 5 | 1 | Documentar API no Swagger | Adicionar exemplos de requisição e resposta | #6B7280 | MEDIA | true | 2026-11-25 18:00:00 | 2026-10-10 15:20:00 | 2026-11-24 17:45:00 |
| 8 | 7 | 1 | Revisar índices compostos | Estudar otimização de consultas por `agenda_id` | #14B8A6 | MEDIA | true | 2026-11-30 20:00:00 | 2026-11-04 19:00:00 | 2026-11-29 21:15:00 |
| 9 | 8 | 1 | Comprar café e filtros | Repor estoque do escritório para a semana | #F97316 | BAIXA | true | 2026-11-07 12:00:00 | 2026-11-05 09:15:00 | 2026-11-06 18:30:00 |
| 10 | 6 | 1 | Aprovar artes da Black Friday | Revisar banners antes do disparo das campanhas | #EC4899 | ALTA | false | 2026-12-09 14:00:00 | 2026-11-11 10:00:00 | 2026-12-04 15:50:00 |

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

## Domínio de Notificação

### 1. Resumo para Apresentação

- **Objetivo do Domínio:** Gerenciar o disparo, o armazenamento e o acompanhamento de avisos enviados aos usuários finais (clientes) e à equipe administrativa da plataforma **Agend.ae**, garantindo entrega contextualizada por prazo, atraso, acúmulo de pendências e eventos críticos de sistema.
- **Tipos de Notificação (Entidades Concretas):**
  - **`AlertaNormal`:** Aviso individual gerado quando uma `Tarefa` ultrapassa o prazo estipulado sem conclusão.
  - **`AlertaCumulativo`:** Resumo periódico que agrupa a quantidade de tarefas pendentes em uma `Agenda` específica.
  - **`Lembrete`:** Aviso preventivo programado com antecedência de `1` a `24` horas antes do vencimento de uma `Tarefa`.
  - **`AlertaMonitoramento`:** Alerta técnico ou de segurança vinculado a uma `Permissao` e direcionado aos administradores (`Admin`), contendo nível de prioridade (`BAIXA`, `MEDIA` ou `ALTA`).
  - **`MensagemMonitoramento`:** Entidade fraca que registra o histórico cronológico de mensagens disparadas dentro de um `AlertaMonitoramento`.
- **Principais Relacionamentos:**
  - `Tarefa` **(1,1)** $\leftrightarrow$ **(0,1)** `AlertaNormal`: Uma tarefa pode gerar no máximo um alerta de atraso, e todo alerta normal pertence a uma única tarefa.
  - `Agenda` **(1,1)** $\leftrightarrow$ **(0,N)** `AlertaCumulativo`: Uma agenda pode acumular vários alertas periódicos ao longo do tempo, e todo alerta cumulativo pertence a uma única agenda.
  - `Tarefa` **(1,1)** $\leftrightarrow$ **(0,1)** `Lembrete`: Uma tarefa pode ter um lembrete antecipado configurado, e todo lembrete pertence a uma única tarefa.
  - `Permissao` **(1,1)** $\leftrightarrow$ **(1,1)** `AlertaMonitoramento`: Cada alerta de monitoramento está associado a uma permissão específica do sistema.
  - `Admin` **(0,N)** $\leftrightarrow$ **(0,N)** `AlertaMonitoramento`: Relacionamento N:N materializado pela tabela associativa **`Admin_AlertaMonitoramento`**, permitindo que vários administradores acompanhem o mesmo alerta e vice-versa.
  - `AlertaMonitoramento` **(1,1)** $\leftrightarrow$ **(0,N)** `MensagemMonitoramento`: Um alerta de monitoramento possui zero ou muitas mensagens disparadas, e cada mensagem depende existencialmente do alerta pai.
- **Regras de Negócio e Integridade:**
  - **Materialização Concreta:** As subclasses de notificação foram materializadas em tabelas próprias para eliminar colunas esparsas (`NULL`) e preservar chaves estrangeiras específicas por contexto (`Tarefa`, `Agenda` e `Permissao`).
  - **Janela de Antecedência (`Lembrete`):** O atributo `antecedencia_horas` aceita apenas valores inteiros entre `1` e `24` (`CHECK (antecedencia_horas BETWEEN 1 AND 24)`).
  - **Contagem Positiva (`AlertaCumulativo`):** O atributo `quantidade_tarefas` deve ser estritamente maior que zero (`CHECK (quantidade_tarefas > 0)`).
  - **Prioridade Restrita (`AlertaMonitoramento`):** O atributo `prioridade` aceita apenas os valores do domínio `('BAIXA', 'MEDIA', 'ALTA')`.
  - **Exclusão em Cascata na Entidade Fraca:** A remoção de um `AlertaMonitoramento` exclui automaticamente todas as suas `MensagemMonitoramento` vinculadas (`ON DELETE CASCADE`), mas preserva os registros de auditoria (`LogAdmin` com `ON DELETE SET NULL`).
- **Normalização:** O domínio atende às **1FN, 2FN e 3FN** (atributos atômicos, ausência de dependências parciais nas chaves simples e compostas e eliminação de dependências transitivas ao referenciar `Tarefa`, `Agenda`, `Permissao` e `Admin` apenas por chaves estrangeiras).

---

### 2. Consultas em Linguagem Natural

_Desejo listar todas as mensagens de monitoramento disparadas para um determinado administrador que pertencem a alertas de monitoramento de prioridade ALTA e ainda não lidos._
- **Tabelas utilizadas:** `MensagemMonitoramento`, `AlertaMonitoramento` e `Admin_AlertaMonitoramento`.
- Consulta-se a tabela associativa `Admin_AlertaMonitoramento` filtrando pelo `admin_id` desejado e realiza-se a junção com `AlertaMonitoramento` (`Admin_AlertaMonitoramento.alerta_monitoramento_id = AlertaMonitoramento.id`), selecionando apenas os registros com `prioridade = 'ALTA'` e `lida = FALSE`.
- A partir das tuplas filtradas de `AlertaMonitoramento`, realiza-se a junção com `MensagemMonitoramento` (`AlertaMonitoramento.id = MensagemMonitoramento.alerta_monitoramento_id`), retornando o histórico de mensagens disparadas (`mensagem` e `data_envio`) ordenado por `data_envio` decrescente.

_Desejo consultar todas as tarefas que possuem simultaneamente um lembrete programado e um alerta normal de atraso ainda não lido._
- **Tabelas utilizadas:** `AlertaNormal`, `Lembrete` e `Tarefa`.
- Realiza-se a junção interna (*INNER JOIN*) entre `AlertaNormal` e `Tarefa` (`AlertaNormal.tarefa_id = Tarefa.id`) filtrando os alertas de atraso cujo atributo `lida` seja igual a `FALSE`.
- Em seguida, realiza-se a junção interna com `Lembrete` (`Tarefa.id = Lembrete.tarefa_id`), garantindo o retorno apenas das tarefas que possuem correspondência em ambas as tabelas, juntamente com o título da tarefa, a mensagem do alerta normal, a `antecedencia_horas` do lembrete e suas respectivas datas de envio.

---

### 3. Amostra Mínima de Dados

> *Nota: Todas as tabelas abaixo contêm entre 5 e 10 tuplas, respeitando as chaves primárias, estrangeiras, restrições de domínio e regras de negócio definidas no esquema relacional. As chaves estrangeiras referenciam registros válidos dos domínios de Tarefa/Agenda (`Tarefa`, `Agenda`) e Usuário/Acesso (`Admin`, `Permissao`, `LogAdmin`).*

## `AlertaNormal`
| id (PK) | tarefa_id (FK) | mensagem | data_envio | lida |
| :---: | :---: | :--- | :--- | :---: |
| 1 | 1 | A tarefa "Modelagem UML de Notificações" está atrasada. | 2026-12-01 09:00:00 | TRUE |
| 2 | 2 | A tarefa "Revisão de Requisitos" ultrapassou o prazo final. | 2026-12-02 14:30:00 | FALSE |
| 3 | 3 | A tarefa "Implementar Testes Unitários" encontra-se em atraso. | 2026-12-03 08:15:00 | FALSE |
| 4 | 4 | A tarefa "Configurar CI/CD no GitHub" está pendente após o prazo. | 2026-12-04 18:00:00 | TRUE |
| 5 | 5 | A tarefa "Normalização do Banco de Dados" está atrasada. | 2026-12-05 10:45:00 | FALSE |

---

## `AlertaCumulativo`
| id (PK) | agenda_id (FK) | quantidade_tarefas | mensagem | data_envio | lida |
| :---: | :---: | :---: | :--- | :--- | :---: |
| 1 | 1 | 3 | Você possui 3 tarefas pendentes na agenda "Faculdade UFCA". | 2026-12-01 08:00:00 | TRUE |
| 2 | 2 | 5 | Você possui 5 tarefas pendentes na agenda "Trabalho Easy Math". | 2026-12-02 08:00:00 | FALSE |
| 3 | 1 | 2 | Você possui 2 tarefas pendentes na agenda "Faculdade UFCA". | 2026-12-03 08:00:00 | FALSE |
| 4 | 3 | 4 | Você possui 4 tarefas pendentes na agenda "Estudos Pessoais". | 2026-12-04 08:00:00 | TRUE |
| 5 | 4 | 6 | Você possui 6 tarefas pendentes na agenda "Projeto Agend.ae". | 2026-12-05 08:00:00 | FALSE |

---

## `Lembrete`
| id (PK) | tarefa_id (FK) | antecedencia_horas | mensagem | data_envio | lida |
| :---: | :---: | :---: | :--- | :--- | :---: |
| 1 | 1 | 24 | Lembrete: "Modelagem UML de Notificações" vence em 24 horas. | 2026-11-30 09:00:00 | TRUE |
| 2 | 2 | 12 | Lembrete: "Revisão de Requisitos" vence em 12 horas. | 2026-12-02 02:30:00 | TRUE |
| 3 | 3 | 6 | Lembrete: "Implementar Testes Unitários" vence em 6 horas. | 2026-12-03 02:15:00 | FALSE |
| 4 | 4 | 2 | Lembrete: "Configurar CI/CD no GitHub" vence em 2 horas. | 2026-12-04 16:00:00 | TRUE |
| 5 | 5 | 1 | Lembrete: "Normalização do Banco de Dados" vence em 1 hora. | 2026-12-05 09:45:00 | FALSE |

---

## `AlertaMonitoramento`
| id (PK) | permissao_id (FK) | prioridade | lida |
| :---: | :---: | :---: | :---: |
| 1 | 1 | ALTA | FALSE |
| 2 | 2 | MEDIA | TRUE |
| 3 | 1 | ALTA | FALSE |
| 4 | 3 | BAIXA | TRUE |
| 5 | 2 | ALTA | FALSE |

---

## `Admin_AlertaMonitoramento`
| admin_id (PK, FK) | alerta_monitoramento_id (PK, FK) |
| :---: | :---: |
| 1 | 1 |
| 1 | 2 |
| 2 | 1 |
| 2 | 3 |
| 3 | 5 |

---

## `MensagemMonitoramento`
> Entidade fraca identificada pela chave composta `(alerta_monitoramento_id, id)`. O atributo `log_admin_id` vincula opcionalmente (`0..1`) a mensagem ao registro de auditoria em `LogAdmin`.

| alerta_monitoramento_id (PK, FK) | id (PK) | log_admin_id (FK) | mensagem | data_envio |
| :---: | :---: | :---: | :--- | :--- |
| 1 | 1 | 1 | Falha crítica detectada no serviço de disparo de e-mails. | 2026-12-01 10:00:00 |
| 1 | 2 | NULL | Nova tentativa de envio falhou: timeout no servidor SMTP. | 2026-12-01 10:15:00 |
| 2 | 1 | 4 | Uso de memória acima de 75% no container da API. | 2026-12-02 11:20:00 |
| 3 | 1 | 3 | Tentativas consecutivas de acesso não autorizado bloqueadas. | 2026-12-03 16:40:00 |
| 5 | 1 | 5 | Latência elevada nas consultas ao banco de dados principal. | 2026-12-05 19:10:00 |