# Domínio de Agenda

> **Escopo:**  
> Domínio de Agenda (Agendas dos Clientes e atributos visuais herdados de Banner)

---


# DER:

![DER Agenda](../assets/DER_agenda.png)


# Esquema Relacional:

![ER Agenda](../assets/ER_agenda.png)


# MER textual

## Visão geral:

O **Domínio de Agenda** descreve como a plataforma **Agend.ae** organiza a rotina de cada cliente em grandes grupos de atividades, como "Faculdade", "Trabalho" ou "Pessoal". Cada agenda pertence a um único cliente, reúne os **Quadros** (e, por meio deles, as **Tarefas**) e define quantas tarefas vencidas podem se acumular antes de o sistema gerar um **Alerta Cumulativo**.

Na modelagem UML, a `Agenda` herda de `Banner` os atributos visuais e de `TimestampMixin` as datas de criação e de atualização. No banco de dados:

1. **Banner** não vira tabela, por ser uma classe abstrata. Seus atributos (`titulo`, `descricao`, `cor` e `imagem_capa`) são replicados na tabela `Agenda`, o mesmo critério usado nas demais heranças do projeto (uma tabela por classe concreta).
2. **StatusAgenda** não vira tabela, por ser uma enumeração. Ela define os valores aceitos pelo atributo `status`.
3. **ObservadorAgenda** não é persistido, porque representa o comportamento do padrão Observer na aplicação, e não um dado.
4. **TimestampMixin** não vira tabela, por ser um mixin. Suas colunas (`data_criacao` e `data_atualizacao`) ficam na tabela `Agenda`, como as de `Banner`.


## Entidades e Atributos

### Agenda
Representa um agrupamento de quadros e tarefas pertencente a um cliente. Os atributos abaixo são os da entidade no DER; a ligação com o cliente é o relacionamento `Possui`, implementado no esquema relacional pela chave estrangeira `cliente_id`.

* **Identificador (`id`):** Código numérico único que identifica cada agenda no sistema (chave primária).
* **Título (`titulo`):** Nome obrigatório da agenda, herdado de `Banner` (ex.: "Faculdade").
* **Descrição (`descricao`):** Texto obrigatório que explica o propósito da agenda, herdado de `Banner`.
* **Cor (`cor`):** Cor obrigatória de identificação visual, em formato hexadecimal (ex.: `#1F5FA8`), herdada de `Banner`.
* **Imagem de Capa (`imagem_capa`):** Imagem opcional exibida no topo da agenda, herdada de `Banner`.
* **Status (`status`):** Estado obrigatório da agenda, que só aceita `ATIVA` ou `ARQUIVADA`. Por padrão, toda agenda nasce `ATIVA`.
* **Limite de Acúmulo (`limite_acumulo_alerta`):** Quantidade obrigatória de tarefas vencidas que, quando atingida, gera um alerta de acúmulo. Deve ser um número inteiro positivo.
* **Data de Criação (`data_criacao`):** Registro obrigatório da data e hora em que a agenda foi criada, herdado de `TimestampMixin`. É preenchido automaticamente com o momento da inserção (valor padrão `now()`).
* **Data de Atualização (`data_atualizacao`):** Registro opcional da última vez em que os dados da agenda foram modificados, herdado de `TimestampMixin`. Fica nulo até a primeira alteração.
* **Progresso (`progresso`):** Atributo derivado (elipse tracejada no DER), calculado a partir das tarefas dos quadros da agenda (proporção de tarefas concluídas). Por isso, não vira coluna na tabela `Agenda`.


### Entidades relacionadas (outros domínios)
Aparecem no DER e no esquema relacional apenas para mostrar as ligações da `Agenda`; seus atributos estão descritos nos arquivos dos respectivos domínios.

* **Cliente** (domínio de Usuário, [usuario.md](usuario.md)): dono das agendas.
* **Quadro** (domínio de Quadro e Tarefa): colunas de organização das tarefas dentro de uma agenda.
* **AlertaCumulativo** (domínio de Aviso): aviso gerado quando a agenda acumula tarefas vencidas.


## Relacionamentos e Cardinalidades

### Relacionamento entre Cliente e Agenda (`Possui`)
* **Descrição:** Cada agenda pertence a um cliente, que pode organizar sua rotina em quantas agendas quiser.
* **Cardinalidade:**
  * Um **Cliente** possui **zero ou várias** **Agendas** — cardinalidade `(0, N)`.
  * Uma **Agenda** pertence a **exatamente 1** **Cliente** — cardinalidade `(1, 1)`.
* **Regra Prática:** Não existe agenda sem dono, e um cliente recém-cadastrado pode ainda não ter nenhuma agenda. A exclusão de um cliente remove em cascata as suas agendas.
* **Implementação Relacional:** a tabela `Agenda` guarda a chave estrangeira obrigatória `cliente_id`, que referencia `Cliente.id`.

### Relacionamento entre Agenda e Quadro (`Organiza`)
* **Descrição:** A agenda organiza as atividades do cliente em quadros.
* **Cardinalidade:**
  * Uma **Agenda** organiza **um ou vários** **Quadros** — cardinalidade `(1, N)`.
  * Um **Quadro** pertence a **exatamente 1** **Agenda** — cardinalidade `(1, 1)`.
* **Regra Prática:** Toda agenda nasce com pelo menos um quadro padrão, e o último quadro restante não pode ser removido. A exclusão de uma agenda remove em cascata os seus quadros e, com eles, as tarefas.
* **Implementação Relacional:** a tabela `Quadro` guarda a chave estrangeira obrigatória `agenda_id`, que referencia `Agenda.id`.

### Relacionamento entre Agenda e Alerta Cumulativo (`Notifica`)
* **Descrição:** Quando a quantidade de tarefas vencidas de uma agenda ativa atinge o seu limite de acúmulo, o sistema registra um alerta cumulativo para ela.
* **Cardinalidade:**
  * Uma **Agenda** pode gerar **zero ou vários** **Alertas Cumulativos** — cardinalidade `(0, N)`.
  * Um **Alerta Cumulativo** pertence a **exatamente 1** **Agenda** — cardinalidade `(1, 1)`.
* **Regra Prática:** Uma agenda sem acúmulo de tarefas vencidas não gera alertas, e uma mesma agenda pode gerar vários ao longo do tempo. A exclusão de uma agenda remove em cascata os alertas vinculados a ela.
* **Implementação Relacional:** a tabela `AlertaCumulativo` guarda a chave estrangeira obrigatória `agenda_id`, que referencia `Agenda.id`.


## Regras de Negócio e Restrições de Integridade

1. **Valores permitidos:** `status` aceita apenas `ATIVA` ou `ARQUIVADA` (valor padrão `ATIVA`), `data_criacao` recebe por padrão o momento da inserção (`now()`), `limite_acumulo_alerta` deve ser maior que zero e `cor` deve estar em formato hexadecimal válido.
2. **Campos obrigatórios:** `cliente_id`, `titulo`, `descricao`, `cor`, `status`, `limite_acumulo_alerta` e `data_criacao` não admitem valor nulo. `imagem_capa` e `data_atualizacao` são opcionais.
3. **Agenda arquivada:** quando `status` = `ARQUIVADA`, a agenda funciona em modo somente leitura: seus quadros não podem ser alterados e novos alertas de acúmulo deixam de ser gerados até que ela seja reativada.
4. **Derivação de Progresso:** o atributo `progresso` existe apenas no nível conceitual (DER) como atributo derivado, devendo ser calculado em tempo de execução a partir das tarefas dos quadros da agenda.
5. **Exclusão em cascata:**
   - A exclusão de um `Cliente` remove suas `Agendas`.
   - A exclusão de uma `Agenda` remove seus `Quadros` (e respectivas `Tarefas`) e os `Alertas Cumulativos` vinculados a ela.
6. **Fronteiras de Domínio (Referência):**
   - Cada `Agenda` relaciona-se com `Cliente` `(N:1)`, `Quadro` `(1:N)` e `AlertaCumulativo` `(1:N)`.
   - A notificação de acúmulo usa o padrão Observer (`ObservadorAgenda`) na aplicação; no banco, fica registrada apenas como linhas da tabela `AlertaCumulativo`.


# Normalização:

## Dependências Funcionais:
`id` → `cliente_id`, `titulo`, `descricao`, `cor`, `imagem_capa`, `status`, `limite_acumulo_alerta`, `data_criacao`, `data_atualizacao`

**Justificativa:** o `id` identifica cada agenda e, por isso, determina todos os demais atributos da tabela. Nenhum outro atributo determina outro: o mesmo `titulo` pode aparecer em agendas com cores diferentes, um mesmo `cliente_id` aparece em várias agendas e o `status` não determina o `limite_acumulo_alerta`.

## 1FN:
Atomicidade verificada de todos os atributos.

**Justificativa:** cada atributo da `Agenda` guarda um único valor: `cor` é um código hexadecimal, `status` é um único valor da enumeração e as datas são valores simples. Os quadros não ficam em uma lista dentro da agenda, e sim na tabela `Quadro`, que referencia a agenda pela chave estrangeira `agenda_id`. O atributo derivado `progresso` não é armazenado.

## 2FN:
Ausência de dependência funcional parcial e coerência com a **1FN**.

**Justificativa:** a chave primária da `Agenda` é simples (`id`), portanto nenhum atributo pode depender de apenas uma parte dela.

## 3FN:
Ausência de dependência funcional transitiva e conformidade com a **2FN**.

**Justificativa:** todos os atributos não chave (`cliente_id`, `titulo`, `descricao`, `cor`, `imagem_capa`, `status`, `limite_acumulo_alerta` e as datas) dependem somente do `id` da agenda. Os dados do cliente ficam na tabela `Cliente` e são obtidos pela chave estrangeira `cliente_id`, sem repetição na `Agenda`.

**Exemplo de um caso ruim:** se a `Agenda` guardasse o atributo `cliente_email`, haveria dependência funcional transitiva, pois `Agenda.id` definiria `cliente_id` e este, por sua vez, `cliente_email`, invalidando a `3FN`. Da mesma forma, armazenar o `progresso` repetiria uma informação que já pode ser obtida das tarefas, e ele teria de ser atualizado a cada tarefa concluída.


# Amostra de Dados:

Dados fictícios da tabela `Agenda`, os mesmos do arquivo consolidado ([modelagem.md](modelagem.md)). Os valores de `cliente_id` referenciam a amostra de `Cliente` do domínio de Usuário, e os títulos e limites de acúmulo batem com os registros de `AlertaCumulativo`.

| id (PK) | cliente_id (FK) | titulo | descricao | cor | imagem_capa | status | limite_acumulo_alerta | data_criacao | data_atualizacao |
| :---: | :---: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | 5 | Estágio | Relatórios e reuniões do estágio supervisionado | #00695C | capa_estagio.png | ATIVA | 4 | 2026-03-10 08:20:00 | 2026-11-28 17:45:00 |
| 2 | 1 | Projeto de Extensão | Oficinas do projeto de extensão na escola | #8E24AA | NULL | ATIVA | 3 | 2026-02-15 14:20:00 | 2026-10-05 11:20:00 |
| 3 | 2 | Viagem de férias | Reservas, documentos e roteiro | #0277BD | capa_viagem.jpg | ARQUIVADA | 2 | 2026-01-12 10:20:00 | 2026-12-07 10:05:00 |
| 4 | 3 | Faculdade | Disciplinas e trabalhos da graduação | #1565C0 | NULL | ATIVA | 5 | 2026-01-18 19:50:00 | 2026-10-08 22:10:00 |
| 5 | 4 | Leituras | Livros para ler ao longo do ano | #6D4C41 | NULL | ATIVA | 1 | 2026-02-10 12:00:00 | NULL |

**O que a amostra mostra:**
- Cada agenda tem um único `cliente_id`, e o cliente 6 não tem nenhuma agenda, o que mostra o mínimo zero do lado `(0, N)` de `Possui`.
- Toda agenda foi criada depois do seu cliente, e toda `data_atualizacao` preenchida é posterior à `data_criacao`.
- A agenda 3 está `ARQUIVADA` e foi arquivada em 2026-12-07, depois do último alerta cumulativo que recebeu (2026-12-06); as demais estão `ATIVA`.
- A agenda 5 pertence ao cliente 4, inativo desde 2026-02-20: foi criada antes da inativação e não tem `data_atualizacao`, pois contas inativas não podem ser alteradas.
- `NULL` aparece apenas em `imagem_capa` e `data_atualizacao`, `limite_acumulo_alerta` é sempre maior que zero e todas as cores estão em formato hexadecimal.
- Não há coluna `progresso`: ele é obtido pela segunda consulta abaixo.

# Consultas em Linguagem Natural:

_Desejo encontrar as agendas ativas de um cliente que acumularam tarefas vencidas em quantidade igual ou maior que o seu limite de acúmulo._
  - Tabelas utilizadas: Agenda, Quadro e Tarefa.
  - Consulta-se a tabela **Agenda**, buscando as linhas cujo `cliente_id` corresponde ao cliente desejado e cujo `status` = `ATIVA`.
  - A partir dessas agendas, consultam-se os seus quadros (`Quadro.agenda_id` = `Agenda.id`) e as tarefas desses quadros (`Tarefa.quadro_id` = `Quadro.id`), considerando apenas as tarefas com `concluida` = `false` e `data_limite` anterior à data e hora atuais.
  - As tarefas encontradas são contadas por agenda, e são retornadas as agendas cuja contagem é maior ou igual ao seu `limite_acumulo_alerta`.

_Desejo saber o progresso de cada agenda de um cliente, ou seja, a porcentagem de tarefas já concluídas em cada uma._
  - Tabelas utilizadas: Agenda, Quadro e Tarefa.
  - Consulta-se a tabela **Agenda**, buscando as linhas cujo `cliente_id` corresponde ao cliente desejado.
  - A partir de cada agenda, consultam-se as tarefas dos seus quadros (`Quadro.agenda_id` = `Agenda.id` e `Tarefa.quadro_id` = `Quadro.id`).
  - Para cada agenda, divide-se a quantidade de tarefas com `concluida` = `true` pelo total de tarefas e multiplica-se por 100, obtendo o atributo derivado `progresso` sem que ele precise ser armazenado. Uma agenda que ainda não tem tarefas aparece com progresso 0.
