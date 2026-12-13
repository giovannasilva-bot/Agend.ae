# Modelagem UML do domínio de Agenda e Banner

<br>

## Descrição Geral
O domínio de **Agenda e Banner** representa a estrutura macro de organização pessoal do cliente e a padronização visual compartilhada pelos principais elementos da plataforma, estruturado por meio de herança a partir de uma classe base abstrata, herança múltipla com o `TimestampMixin`, composições com controle de ciclo de vida e padrão Observer.

<br>

## Classes de domínio:
- **Banner** (Classe Abstrata / ABC): classe base abstrata que centraliza atributos e validações visuais reutilizáveis;
- **Agenda** (TimestampMixin, Banner): classe concreta que herda de `Banner` e de `TimestampMixin` (herança múltipla) e gerencia os quadros, o estado operacional, o cálculo de progresso e a verificação de acúmulo de tarefas vencidas;
- **StatusAgenda** (Enum): enumeração que define os estados operacionais válidos da agenda (`ATIVA` e `ARQUIVADA`);
- **ObservadorAgenda** (ABC): interface abstrata que define o contrato para notificação polimórfica de acúmulo de tarefas vencidas.

<br>

## Descrição das entidades

### Banner (Classe Abstrata):
Classe base abstrata (sem instanciamento independente no domínio) que reúne os atributos visuais e descritivos (`titulo`, `descricao`, `cor` em formato hexadecimal e `imagem_capa` opcional) herdados por `Agenda`, `Quadro` e `Tarefa`. Não possui identificador próprio nem ciclo de vida independente, centralizando a validação da cor hexadecimal e a atualização padronizada dos metadados visuais com encapsulamento (`@property`).

### Agenda:
Representa um macro-agrupamento de atividades pertencente a um `Cliente` (ex.: "Faculdade", "Trabalho", "Pessoal"). Herda os atributos visuais de `Banner` e mantém atributos próprios encapsulados (`id`, `status` e `limite_acumulo_alerta`), além da coleção de `Quadros` e da lista de observadores registrados. As datas de criação e de última atualização (`data_criacao` e `data_atualizacao`) são herdadas de `TimestampMixin`. O vínculo com o `Cliente` é representado pela composição no diagrama; a chave estrangeira `cliente_id` existe apenas no esquema relacional. É responsável por gerenciar seus quadros, controlar seu ciclo de arquivamento/reativação, calcular o progresso pessoal das atividades e verificar o acúmulo de tarefas vencidas (enquanto consultas filtradas por período para o calendário são atendidas pelas camadas de repositório e serviços sobre o banco de dados).

### StatusAgenda:
Modela formalmente os estados operacionais de uma agenda (`ATIVA` e `ARQUIVADA`). Quando arquivada, a agenda passa a operar em modo somente leitura, bloqueando alterações em seus quadros e suspendendo novos disparos de alertas cumulativos até ser reativada. É o tipo do atributo `status` da `Agenda`, ligação representada no diagrama como dependência.

### ObservadorAgenda:
Define o contrato abstrato de notificação para o padrão **Observer**, desacoplando a detecção de acúmulo de tarefas vencidas na `Agenda` das ações reativas do sistema — como a geração de um `AlertaCumulativo` ou o registro de auditoria no histórico do cliente (`HCliente`/`LogCliente`). Seu único método, `notificar_acumulo(agenda, qtd_vencidas)`, é abstrato e deve ser implementado por cada observador concreto.

<br>

## Diagrama UML:

```mermaid
classDiagram

  class Banner {
    <<abstract>>
    #titulo: str
    #descricao: str
    #cor: str
    #imagem_capa: Optional~str~
    +validar_cor_hex(cor: str) bool
    +atualizar_banner(titulo: str, descricao: str, cor: str, imagem_capa: Optional~str~) None
  }

  class TimestampMixin {
    <<mixin>>
    #data_criacao: datetime
    #data_atualizacao: datetime
    #registrar_atualizacao() None
  }

  class Agenda {
    -id: int
    -status: StatusAgenda
    -limite_acumulo_alerta: int
    -quadros: list~Quadro~
    -observadores: list~ObservadorAgenda~
    +adicionar_quadro(quadro: Quadro) None
    +remover_quadro(quadro_id: int) None
    +listar_quadros() list~Quadro~
    +arquivar() None
    +reativar() None
    +calcular_progresso() float
    +registrar_observador(observador: ObservadorAgenda) None
    +remover_observador(observador: ObservadorAgenda) None
    +verificar_acumulo_vencidas() bool
  }

  class StatusAgenda {
    <<enumeration>>
    ATIVA
    ARQUIVADA
  }

  class ObservadorAgenda {
    <<abstract>>
    +notificar_acumulo(agenda: Agenda, qtd_vencidas: int) None*
  }

  class Cliente {
    <<externo>>
  }

  class Quadro {
    <<externo>>
  }

  class Tarefa {
    <<externo>>
  }

  class AlertaCumulativo {
    <<externo>>
  }

  Banner <|-- Agenda
  TimestampMixin <|-- Agenda
  Banner <|-- Quadro
  Banner <|-- Tarefa
  Cliente "1" *-- "0..*" Agenda : possui
  Agenda "1" *-- "1..*" Quadro : contém
  Agenda "1" *-- "0..*" AlertaCumulativo : origina
  Agenda "1" o-- "0..*" ObservadorAgenda : notifica
  Agenda ..> StatusAgenda : usa
```

<br>

## Regras de negócio e mecanismos principais

### Reuso via Classe Abstrata (Banner):
- Aplicado por herança nas classes `Agenda`, `Quadro` e `Tarefa`, evitando duplicação de código e garantindo validação única dos metadados visuais sem ambiguidade conceitual.

### Herança múltipla com TimestampMixin (Agenda, Banner e TimestampMixin):
- A `Agenda` herda de duas classes com responsabilidades independentes: de `Banner`, os metadados visuais; de `TimestampMixin`, o registro temporal (`data_criacao` e `data_atualizacao`). Como as duas não compartilham atributos nem métodos, a herança múltipla mantém baixo acoplamento e não gera ambiguidade conceitual.
- `data_criacao` é definida no momento em que a agenda é criada, e `data_atualizacao` permanece nula até a primeira alteração.
- Toda operação que altera a agenda — `arquivar()`, `reativar()`, `adicionar_quadro()`, `remover_quadro()`, `atualizar_banner()` e o setter de `limite_acumulo_alerta` — chama `registrar_atualizacao()`, que atualiza `data_atualizacao`.

### Ciclo de vida e composições (Cliente, Agenda, Quadro e AlertaCumulativo):
- Toda `Agenda` pertence a exatamente 1 `Cliente` (composição `1 → 0..*`) e nasce obrigatoriamente com ao menos 1 `Quadro` padrão (composição `1 → 1..*`).
- Não é permitido remover o último `Quadro` restante nem alterar quadros de uma agenda arquivada, levantando, respectivamente, `UltimoQuadroError` e `AgendaArquivadaError`.
- A exclusão de uma `Agenda` remove em cascata seus `Quadros` (e respectivas `Tarefas`) e os `AlertasCumulativos` vinculados diretamente a ela.

### Validações de dados e transições de estado:
- A cor de `Banner` deve estar em formato hexadecimal válido e o `limite_acumulo_alerta` da `Agenda` deve ser um inteiro positivo. Os dois são validados no construtor e nos setters (`@property`), e valores inválidos levantam `ValueError`.
- Arquivar uma agenda já arquivada ou reativar uma agenda ativa levanta `TransicaoStatusInvalidaError`, mantendo `StatusAgenda` sempre em um estado válido.

### Notificação de acúmulo com Padrão Observer (Agenda e ObservadorAgenda):
- Ao verificar as tarefas vencidas (não concluídas e com prazo já encerrado) de uma agenda ativa por meio de `verificar_acumulo_vencidas()`, caso o total atinja ou ultrapasse `limite_acumulo_alerta`, a `Agenda` notifica seus observadores registrados por polimorfismo.
- A relação entre `Agenda` e `ObservadorAgenda` é de agregação (`1 → 0..*`), preservando independência de ciclo de vida e baixo acoplamento entre a entidade de domínio e os serviços ouvintes.
- Os observadores concretos ficam na camada de serviços e implementam `ObservadorAgenda`, enquanto a `Agenda`, no domínio, conhece apenas a abstração; assim, o domínio não depende da camada de serviços. A inclusão e a retirada de ouvintes são feitas por `registrar_observador()` e `remover_observador()`.

### Notação UML adotada no diagrama:
- `Banner` e `ObservadorAgenda` são classes abstratas (ABC) e recebem o estereótipo «abstract»; em `ObservadorAgenda`, `notificar_acumulo()` aparece em itálico por ser um método abstrato.
- `StatusAgenda` («enumeration») se liga à `Agenda` por dependência, pois é apenas o tipo do atributo `status`.
- `TimestampMixin` («mixin») é compartilhado com outras classes do sistema e se liga à `Agenda` por herança; seus atributos e o método `registrar_atualizacao()` são protegidos (`#`).
- Classes de outros domínios (`Cliente`, `Quadro`, `Tarefa` e `AlertaCumulativo`) aparecem apenas com o nome e o estereótipo «externo».
- Os atributos de `Banner` são protegidos (`#`) e os de `Agenda` são privados (`-`); o acesso externo é feito por `@property`.
- Ligações com outras classes aparecem apenas como associações (composição, agregação ou dependência). Chaves estrangeiras, como `cliente_id`, não são atributos das classes e ficam somente no esquema relacional.

### Princípios SOLID aplicados:
- **SRP:** `Banner` trata apenas dos metadados visuais, `TimestampMixin` apenas do registro temporal, a `Agenda` concentra as regras da própria agenda e as consultas por período ficam nos repositórios e serviços.
- **OCP:** novas reações ao acúmulo de tarefas vencidas entram como novos observadores, sem alterar o código da `Agenda`.
- **ISP:** `ObservadorAgenda` expõe um único método, `notificar_acumulo()`, e nenhum observador precisa implementar operações que não usa.
- **DIP:** a `Agenda` depende da abstração `ObservadorAgenda`, e não dos serviços concretos que geram alertas ou registram logs.