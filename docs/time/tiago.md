# Acompanhamento de Responsabilidades:

> Tiago Pereira da Silva | tiagopds-dev

# POO:

## 01 - Modelagem do domínio de Agenda e Banner:
Realizei a modelagem UML e a descrição referentes ao domínio de Agenda e Banner.

**Mapeei as classes:**
- Banner(ABC);
- Agenda(Banner);
- StatusAgenda(Enum);
- ObservadorAgenda(ABC).

**Além disso, alinhei a proposição do padrão de projeto Observer.**
- Será utilizado para avisar o sistema quando uma agenda acumula tarefas vencidas.
- Desacopla a detecção do acúmulo, feita pela `Agenda`, das ações que reagem a ele (geração de alertas e registro de auditoria).
- Permite adicionar novas reações sem alterar a `Agenda` (OCP), que depende apenas da abstração `ObservadorAgenda` (DIP).

## 02 - Revisão da modelagem:
Revisei a modelagem com base na validação da modelagem UML e no quadro de divergências levantadas pela equipe.

**Ajustes aplicados:**
- Banner passou a ser representada com o estereótipo «abstract», alinhando texto e diagrama.
- StatusAgenda passou a se ligar à Agenda por dependência, já que é apenas o tipo do atributo `status`.
- `notificar_acumulo()` foi marcado como método abstrato em ObservadorAgenda, e a Agenda ganhou `remover_observador()`.
- Foram documentadas as validações de dados, as exceções de domínio e os princípios SOLID aplicados.

**Pontos levados para decisão da equipe:**
- Regra de disparo do alerta de acúmulo e vínculo do Alerta com a Agenda (com Notificação).
- Adoção do SerializeMixin ou de outro mixin para cumprir a herança múltipla exigida.
- Alinhamento do diagrama de Quadro e Tarefa com a Banner e padronização da representação de chaves estrangeiras.

---

# BD:

## 01 - Modelagem de banco de dados do domínio de Agenda:
Realizei a modelagem de banco de dados do domínio de Agenda, a partir da modelagem UML de Agenda e Banner, e a documentei em [`docs/modelagem_bd/agenda.md`](../modelagem_bd/agenda.md).

**Mapeei a entidade, seus atributos e relacionamentos:**
- `Agenda`, com os atributos de `Banner` replicados na própria tabela, já que `Banner` é abstrata e não vira tabela;
- `Cliente` (0, N) — Possui — (1, 1) `Agenda`;
- `Agenda` (1, N) — Organiza — (1, 1) `Quadro`;
- `Agenda` (0, N) — Notifica — (1, 1) `AlertaCumulativo`;
- `progresso` como atributo derivado no DER, calculado a partir das tarefas e sem coluna na tabela.

**Defini as restrições do esquema relacional:**
- `cliente_id` como chave estrangeira obrigatória (NN);
- `status` com valor padrão `ATIVA` (DF), aceitando apenas `ATIVA` ou `ARQUIVADA`;
- `limite_acumulo_alerta` obrigatório e maior que zero, e `cor` em formato hexadecimal;
- exclusão em cascata de `Cliente` para `Agenda` e de `Agenda` para `Quadro` e `AlertaCumulativo`.

**Além disso, documentei:**
- o MER textual, com visão geral, entidades e atributos, relacionamentos, cardinalidades e regras de integridade;
- as dependências funcionais e a justificativa de normalização (1FN, 2FN e 3FN);
- uma amostra de dados com 10 tuplas da tabela `Agenda`;
- duas consultas em linguagem natural: as agendas que atingiram o limite de acúmulo de tarefas vencidas e o progresso de cada agenda.