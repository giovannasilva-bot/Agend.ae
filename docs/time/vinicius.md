# Acompanhamento de Responsabilidades:

> Vinícius Gabriel Oliveira Santos | viniciusgabrielos

# POO:

## 01 - Modelagem do domínio de notificações:
Realizei a modelagem UML e a descrição completa referentes ao domínio de notificações da plataforma.

**Mapeei as classes:**
- Notificacao(ABC);
- Alerta(ABC);
- AlertaNormal(Alerta);
- AlertaCumulativo(Alerta);
- AlertaMonitoramento(Alerta);
- MensagemMonitoramento;
- Lembrete(Notificacao).

**Além disso alinhei a proposição de padrões de projeto e arquitetura:**
- Aplicação de Herança (classes abstratas `Notificacao` e `Alerta`) para compartilhamento de atributos e comportamentos comuns.
- Aplicação de Composição entre `AlertaMonitoramento` e `MensagemMonitoramento`, separando a regra de monitoramento dos disparos ocorridos, mostrando que `MensagemMonitoramento` é uma entidade fraca.


## 02 - Revisão e sincronização do domínio de notificações:
Realizei a revisão da modelagem orientada a objetos, integrando o domínio de notificações com os demais domínios do sistema (`Quadro/Tarefa`, `Agenda`, `Usuário` e `Log`).

**Alinhamentos realizados:**
- Sincronização dos atributos comuns na classe abstrata `Alerta` (`lida`, `prioridade` e método `marcar_como_lida()`).
- Definição das regras de negócio, cardinalidades e restrições de antecedência dos lembretes e limites de acúmulo de alertas.
- Integração do fluxo de monitoramento administrativo vinculado às permissões (`Permissao`) e administradores inscritos (`Admin`).

---

<br>
<br>

# BD:

## 01 - Modelagem Conceitual (DER) e Lógica (Esquema Relacional):
Realizei a modelagem do banco de dados do domínio de notificações, adotando a estratégia de materialização direta das entidades concretas (evitando tabelas genéricas abstratas e colunas nulas).

**Estruturei as entidades e relacionamentos:**
- `AlertaNormal` (vínculo `1:0..1` com `Tarefa` com restrição `UNIQUE` e exclusão em cascata);
- `AlertaCumulativo` (vínculo `1:0..N` com `Agenda`);
- `Lembrete` (vínculo `1:0..1` com `Tarefa` com restrição `UNIQUE` e janela de antecedência de 1 a 24 horas);
- `AlertaMonitoramento` (configuração de monitoramento `1:0..1` com `Permissao`);
- `Admin_AlertaMonitoramento` (tabela associativa `N:N` entre `Admin` e `AlertaMonitoramento`);
- `MensagemMonitoramento` (entidade fraca dependente de `AlertaMonitoramento` com `ON DELETE CASCADE` e vínculo `1:0..1` com `LogAdmin`).

## 02 - MER Textual, Normalização e Consultas:
Realizei a documentação técnica completa do banco de dados do domínio de notificações (`notificacao.md`).

**Entregas realizadas:**
- Descrição detalhada de entidades, atributos, cardinalidades, regras de negócio e integridade referencial.
- Verificação formal e justificativa de conformidade com as três formas normais (**1FN, 2FN e 3FN**), incluindo análise da chave composta na tabela associativa `Admin_AlertaMonitoramento`.
- Elaboração de consultas em linguagem natural cruzando os domínios de Notificação, Tarefa/Quadro, Agenda e Usuário/Permissões.
- Criação de massa de dados de teste (5 tuplas por tabela) e validação da integridade referencial cruzada com os demais domínios do projeto.