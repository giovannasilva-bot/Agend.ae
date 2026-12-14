# 👤 Modelagem UML do domínio de Aviso:

## Descrição Geral

O Domínio de Avisos representa as comunicações exibidas aos usuários (**Clientes** e **Administradores**) durante o uso da plataforma, sendo dividido em avisos automáticos, gerados a partir das regras de negócio e eventos do sistema, e avisos personalizados, programados pelo próprio Cliente.

A modelagem utiliza herança para representar os diferentes tipos de avisos, compartilhando atributos e comportamentos comuns por meio de classes abstratas.

## Classes de domínio:

- **Aviso (ABC):** classe abstrata base dos avisos;
- **Alerta (ABC):** classe abstrata que representa avisos automáticos gerados pelo sistema;
- **AlertaNormal (Alerta):** classe concreta responsável por alertar individualmente sobre tarefas não concluídas após o prazo;
- **AlertaCumulativo (Alerta):** classe concreta responsável por alertar sobre o acúmulo de tarefas vencidas em uma Agenda;
- **AlertaMonitoramento:** classe concreta que representa a regra de vigilância vinculada a uma Permissão administrativa e aos Admins inscritos;
- **MensagemMonitoramento (Alerta):** classe concreta (entidade fraca no banco, sem `id` próprio) associada por composição ao `AlertaMonitoramento`, responsável por registrar cada disparo ocorrido quando a permissão monitorada é executada;
- **Admin_MensagemMonitoramento:** classe associativa que controla individualmente o status de leitura (`lida`) de cada `MensagemMonitoramento` por `Admin` inscrito;
- **Lembrete (Aviso):** classe concreta que representa avisos personalizados e programados pelo Cliente.

## Relações e Regras de Negócio

### Aviso:

Responsável por agrupar os atributos e comportamentos comuns aos diferentes tipos de avisos.
- Classe abstrata, especializada por `Alerta` e `Lembrete`.
- Possui os atributos comuns `id`, `mensagem` e `data_envio`.
- Não é instanciada diretamente, servindo como estrutura-base para suas especializações.

### Alerta:

Representa avisos gerados automaticamente pelo sistema, a partir das condições identificadas nas tarefas, agendas ou ações administrativas monitoradas.
- Classe abstrata, especializada por `AlertaNormal`, `AlertaCumulativo` e `MensagemMonitoramento`.
- Possui os atributos comuns aos alertas: `lida` (indicador booleano de visualização) e `prioridade` (nível de urgência do alerta).
- Disponibiliza o método `+marcar_como_lida(): void` para controle de leitura na interface.
- Seus registros são gerados conforme as regras de negócio de cada especialização, não sendo criados manualmente pelo Cliente.

### AlertaNormal:

Representa o alerta individual gerado quando uma tarefa ultrapassa seu prazo e não foi marcada como concluída.
- Cada `AlertaNormal` está associado obrigatoriamente a uma única `Tarefa`.
- Uma `Tarefa` pode possuir 0 ou 1 `AlertaNormal`, considerando que tarefas concluídas dentro do prazo não precisam gerar esse alerta.
- É gerado automaticamente quando o sistema identifica que uma tarefa não foi concluída após seu prazo.
- A mensagem informa ao Cliente sobre a tarefa que permaneceu vencida após o prazo estabelecido.
- A prioridade do alerta reflete a prioridade da `Tarefa` associada.

### AlertaCumulativo:

Representa o alerta gerado quando a quantidade de tarefas vencidas de uma Agenda atinge o limite de acúmulo definido pelo Cliente.
- Cada `AlertaCumulativo` está associado obrigatoriamente a uma única `Agenda`.
- Uma `Agenda` pode possuir 0 ou N `AlertasCumulativos`, permitindo o registro de diferentes ocorrências ao longo do tempo.
- O limite de tarefas vencidas necessário para gerar esse alerta é personalizado por Agenda, por meio do atributo `limite_acumulo_alerta`, pertencente à classe `Agenda`.
- Possui o atributo `total_tarefas_acumuladas`, registrando a quantidade exata de tarefas vencidas que disparou o alerta.
- A geração é realizada automaticamente pelo sistema, conforme a quantidade de tarefas vencidas e o limite configurado para a Agenda.

### AlertaMonitoramento e MensagemMonitoramento:

Representam o mecanismo de vigilância sobre execuções de permissões administrativas sensíveis, separando a **configuração do monitoramento** dos **avisos disparados**:
- **`AlertaMonitoramento`:** cadastrado previamente como regra de vigilância para monitorar uma `Permissao` específica (relação `1:0..1`, evitando alterações na tabela de Permissões) e vincular os `Admins` inscritos para receber os avisos (relação `0..*:0..*`).
- **`MensagemMonitoramento` (Alerta / Composição):** especialização de `Alerta` ligada por composição ao `AlertaMonitoramento`, que pode disparar `0 ou N` instâncias ao longo do tempo. Sempre que um `LogAdmin` é registrado para a permissão monitorada, um `Observer` (mantendo o Princípio da Responsabilidade Única desacoplado do `@log_register`) cria uma nova `MensagemMonitoramento` contendo `data_envio`, `mensagem` e `prioridade`, associada ao respectivo registro de auditoria (`LogAdmin`).
- **Leitura Individual (`Admin_MensagemMonitoramento`):** ao disparar uma `MensagemMonitoramento`, o sistema registra o vínculo com cada `Admin` inscrito (`Admin` $\times$ `MensagemMonitoramento`), permitindo controlar `lida` individualmente por administrador.
- A remoção de um `AlertaMonitoramento` exclui em cascata todas as suas `MensagemMonitoramento` vinculadas.

### Lembrete:

Representa um aviso personalizado pelo Cliente para receber um aviso antecipado sobre uma tarefa.
- Cada `Lembrete` está associado obrigatoriamente a uma única `Tarefa`.
- Uma `Tarefa` pode possuir 0 ou 1 `Lembrete`, permitindo que o Cliente escolha se deseja ou não programar um aviso.
- O Cliente define a antecedência do envio, podendo escolher um intervalo entre 1 e 24 horas antes do horário da tarefa.
- O horário de envio é calculado com base no horário da tarefa subtraído da antecedência escolhida.
- Caso a tarefa ou a antecedência do lembrete seja alterada, o horário de envio deve ser reprogramado.
- A exclusão de uma `Tarefa` remove em cascata seu respectivo `Lembrete`.

## Modelagem UML:

```mermaid
classDiagram
    class Aviso {
        <<abstract>>
        -id: int
        #mensagem: string
        #data_envio: Datetime
    }

    class Alerta {
        <<abstract>>
        #lida: bool
        #prioridade: Prioridade
        +marcar_como_lida(): void
    }

    class AlertaNormal

    class AlertaCumulativo {
        -total_tarefas_vencidas: int
    }

    class AlertaMonitoramento {
        -id: int
        -descricao: string
        -data_criacao: Datetime
        +notificar_admins(): void
    }

    class MensagemMonitoramento {
        -data_envio: Datetime
        -mensagem: string
    }

    class Admin_MensagemMonitoramento {
        -lida: bool
        +marcar_como_lida(): void
    }

    class Lembrete {
        -antecedencia_horas: int
        +calcular_horario_envio(): Datetime
        +reprogramar(): void
    }

    class Tarefa {
        <<externo>>
    }

    class Agenda {
        <<externo>>
    }

    class Permissao {
        <<externo>>
    }

    class Admin {
        <<externo>>
    }

    class LogAdmin {
        <<externo>>
    }

    Aviso <|-- Alerta : Herança
    Aviso <|-- Lembrete : Herança
    Alerta <|-- AlertaNormal : Herança
    Alerta <|-- AlertaCumulativo : Herança
    Alerta <|-- MensagemMonitoramento : Herança

    Tarefa "1" *-- "0..1" AlertaNormal : gera
    Tarefa "1" *-- "0..1" Lembrete : possui
    Agenda "1" *-- "0..*" AlertaCumulativo : dispara
    Permissao "1" -- "0..1" AlertaMonitoramento : monitorada por
    Admin "0..*" -- "0..*" AlertaMonitoramento : inscrito em
    AlertaMonitoramento "1" *-- "0..*" MensagemMonitoramento : dispara
    LogAdmin "1" -- "0..1" MensagemMonitoramento : origina
    Admin "1" -- "0..*" Admin_MensagemMonitoramento : possui
    MensagemMonitoramento "1" -- "0..*" Admin_MensagemMonitoramento : direcionada em
```