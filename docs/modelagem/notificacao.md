# 👤 Modelagem UML do domínio de Notificações:

## Descrição Geral

O Domínio de Notificações representa as comunicações exibidas aos usuários (**Clientes** e **Administradores**) durante o uso da plataforma, sendo dividido em notificações automáticas, geradas a partir das regras de negócio e eventos do sistema, e notificações personalizadas, programadas pelo próprio Cliente.

A modelagem utiliza herança para representar os diferentes tipos de notificações, compartilhando atributos e comportamentos comuns por meio de classes abstratas.

## Classes de domínio:

- **Notificacao (ABC):** classe abstrata base das notificações;
- **Alerta (ABC):** classe abstrata que representa notificações automáticas geradas pelo sistema;
- **AlertaNormal (Alerta):** classe concreta responsável por alertar individualmente sobre tarefas não concluídas;
- **AlertaCumulativo (Alerta):** classe concreta responsável por alertar sobre o acúmulo de tarefas pendentes em uma Agenda;
- **AlertaMonitoramento (Alerta):** classe concreta que representa a regra de monitoramento vinculada a uma Permissão administrativa e aos Admins inscritos;
- **MensagemMonitoramento:** classe concreta (entidade fraca no banco) associada por composição ao `AlertaMonitoramento`, responsável por registrar cada disparo ocorrido quando a permissão monitorada é executada;
- **Lembrete (Notificacao):** classe concreta que representa notificações personalizadas e programadas pelo Cliente.

## Relações e Regras de Negócio

### Notificacao:

Responsável por agrupar os atributos e comportamentos comuns aos diferentes tipos de notificações.
- Classe abstrata, especializada por `Alerta` e `Lembrete`.
- Possui os atributos comuns `id`, `mensagem` e `data_envio`.
- Não é instanciada diretamente, servindo como estrutura-base para suas especializações.

### Alerta:

Representa notificações geradas automaticamente pelo sistema, a partir das condições identificadas nas tarefas, agendas ou ações administrativas monitoradas.
- Classe abstrata, especializada por `AlertaNormal`, `AlertaCumulativo` e `AlertaMonitoramento`.
- Possui os atributos comuns aos alertas: `lida` (indicador booleano de visualização) e `prioridade` (nível de urgência do alerta).
- Disponibiliza o método `+marcar_como_lida(): void` para controle de leitura na interface.
- Seus registros são gerados conforme as regras de negócio de cada especialização, não sendo criados manualmente pelo Cliente.

### AlertaNormal:

Representa o alerta individual gerado quando uma tarefa ultrapassa seu prazo e não foi marcada como concluída.
- Cada `AlertaNormal` está associado obrigatoriamente a uma única `Tarefa`.
- Uma `Tarefa` pode possuir 0 ou 1 `AlertaNormal`, considerando que tarefas concluídas dentro do prazo não precisam gerar esse alerta.
- É gerado automaticamente quando o sistema identifica que uma tarefa não foi concluída após seu prazo.
- A mensagem informa ao Cliente sobre a tarefa que permaneceu pendente após o prazo estabelecido.
- A prioridade do alerta reflete a prioridade da `Tarefa` associada.

### AlertaCumulativo:

Representa o alerta gerado quando a quantidade de tarefas pendentes de uma Agenda atinge o limite de acúmulo definido pelo Cliente.
- Cada `AlertaCumulativo` está associado obrigatoriamente a uma única `Agenda`.
- Uma `Agenda` pode possuir 0 ou N `AlertasCumulativos`, permitindo o registro de diferentes ocorrências ao longo do tempo.
- O limite de tarefas pendentes necessário para gerar esse alerta é personalizado por Agenda, por meio do atributo `limite_acumulo_alerta`, pertencente à classe `Agenda`.
- Possui o atributo `total_tarefas_acumuladas`, registrando a quantidade exata de tarefas pendentes que disparou o alerta.
- A geração é realizada automaticamente pelo sistema, conforme a quantidade de tarefas pendentes e o limite configurado para a Agenda.

### AlertaMonitoramento e MensagemMonitoramento:

Representam o mecanismo de vigilância sobre execuções de permissões administrativas sensíveis, separando a **configuração do monitoramento** dos **disparos ocorridos**:
- **`AlertaMonitoramento`:** cadastrado previamente para monitorar uma `Permissao` específica (relação `1:1`, evitando alterações na tabela de Permissões) e vincular os `Admins` inscritos para receber os avisos (relação `N:N`).
- **`MensagemMonitoramento` (Composição / Entidade Fraca):** cada `AlertaMonitoramento` pode possuir `0 ou N` instâncias de `MensagemMonitoramento`. Sempre que um `LogAdmin` é registrado para a permissão monitorada, um `Observer` (mantendo o Princípio da Responsabilidade Única desacoplado do `@log_register`) cria uma nova `MensagemMonitoramento` contendo `data_envio`, `mensagem` e a referência ao `log_id`, disponibilizando o aviso aos Admins inscritos.
- A remoção de um `AlertaMonitoramento` exclui em cascata todas as suas `MensagemMonitoramento` vinculadas.

### Lembrete:

Representa uma notificação personalizada pelo Cliente para receber um aviso antecipado sobre uma tarefa.
- Cada `Lembrete` está associado obrigatoriamente a uma única `Tarefa`.
- Uma `Tarefa` pode possuir 0 ou 1 `Lembrete`, permitindo que o Cliente escolha se deseja ou não programar um aviso.
- O Cliente define a antecedência do envio, podendo escolher um intervalo entre 1 e 24 horas antes do horário da tarefa.
- O horário de envio é calculado com base no horário da tarefa subtraído da antecedência escolhida.
- Caso a tarefa ou a antecedência do lembrete seja alterada, o horário de envio deve ser reprogramado.
- A exclusão de uma `Tarefa` remove em cascata seu respectivo `Lembrete`.

## Modelagem UML:

```mermaid
classDiagram
    class Notificacao {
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

    class AlertaNormal {
    }

    class AlertaCumulativo {
        -total_tarefas_acumuladas: int
    }

    class AlertaMonitoramento {
        +notificar_admins(): void
    }

    class MensagemMonitoramento {
        -id: int
        -data_envio: Datetime
        -mensagem: string
        -log_id: int
    }

    class Lembrete {
        -antecedencia_horas: int
        +calcular_horario_envio(): Datetime
        +reprogramar(): void
    }

    Notificacao <|-- Alerta : Herança
    Notificacao <|-- Lembrete : Herança
    Alerta <|-- AlertaNormal : Herança
    Alerta <|-- AlertaCumulativo : Herança
    Alerta <|-- AlertaMonitoramento : Herança
    AlertaMonitoramento "1" *-- "0..*" MensagemMonitoramento : Composição