# 👤 Modelagem UML do domínio de Notificações:

## Descrição Geral

O Domínio de Notificações representa as comunicações exibidas ao Cliente durante o uso da plataforma, sendo dividido em notificações automáticas, geradas a partir das regras de negócio do sistema, e notificações personalizadas, programadas pelo próprio Cliente.

A modelagem utiliza herança para representar os diferentes tipos de notificações, compartilhando atributos e comportamentos comuns por meio de uma classe abstrata.

## Classes de domínio:

- **Notificacao (ABC):** classe abstrata base das notificações;
- **Alerta (ABC):** classe abstrata que representa notificações automáticas geradas pelo sistema;
- **AlertaNormal (Alerta):** classe concreta responsável por alertar individualmente sobre tarefas não concluídas;
- **AlertaCumulativo (Alerta):** classe concreta responsável por alertar sobre o acúmulo de tarefas pendentes em uma Agenda;
- **Lembrete (Notificacao):** classe concreta que representa notificações personalizadas e programadas pelo Cliente.

## Relações e Regras de Negócio

### Notificacao:

Responsável por agrupar os atributos e comportamentos comuns aos diferentes tipos de notificações.
- Classe abstrata, especializada por `Alerta` e `Lembrete`.
- Possui os atributos comuns `id`, `mensagem` e `data_envio`.
- Não é instanciada diretamente, servindo como estrutura-base para suas especializações.

### Alerta:

Representa notificações geradas automaticamente pelo sistema, a partir das condições identificadas na situação das tarefas e agendas.
- Classe abstrata, especializada por `AlertaNormal` e `AlertaCumulativo`.
- Seus registros são gerados pelo próprio sistema, não sendo criados ou personalizados manualmente pelo Cliente.
- A geração dos alertas ocorre conforme as regras de negócio estabelecidas para cada especialização.

### AlertaNormal:

Representa o alerta individual gerado quando uma tarefa ultrapassa seu prazo e não foi marcada como concluída.
- Cada `AlertaNormal` está associado obrigatoriamente a uma única `Tarefa`.
- Uma `Tarefa` pode possuir 0 ou 1 `AlertaNormal`, considerando que tarefas concluídas dentro do prazo não precisam gerar esse alerta.
- É gerado automaticamente quando o sistema identifica que uma tarefa não foi concluída após seu prazo.
- A mensagem informa ao Cliente sobre a tarefa que permaneceu pendente após o prazo estabelecido.
- A prioridade da tarefa pode ser consultada a partir da própria `Tarefa`, não sendo necessário duplicar essa informação no alerta.

### AlertaCumulativo:

Representa o alerta gerado quando a quantidade de tarefas pendentes de uma Agenda atinge o limite de acúmulo definido pelo Cliente.
- Cada `AlertaCumulativo` está associado obrigatoriamente a uma única `Agenda`.
- Uma `Agenda` pode possuir 0 ou N `AlertasCumulativos`, permitindo o registro de diferentes ocorrências ao longo do tempo.
- O limite de tarefas pendentes necessário para gerar esse alerta é personalizado por Agenda, por meio do atributo `limite_acumulo_alerta`, pertencente à classe `Agenda`.
- A notificação informa ao Cliente a quantidade de tarefas pendentes acumuladas.
- A geração é realizada automaticamente pelo sistema, conforme a quantidade de tarefas pendentes e o limite configurado para a Agenda.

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
    }

    class AlertaNormal {
    }

    class AlertaCumulativo {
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
```

**Observação:** As associações com `Tarefa` e `Agenda` são descritas nas regras de negócio, mas não aparecem no diagrama acima porque o escopo deste UML contempla somente as classes do domínio de Notificações.