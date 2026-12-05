# Acompanhamento de Responsabilidades:

> Tiago Pereira da Silva | tiagopds-dev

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
Revisei a modelagem com base na validação da modelagem UML e no quadro de divergências levantados pela equipe.

**Ajustes aplicados:**
- Banner passou a ser representada com o estereótipo «abstract», alinhando texto e diagrama.
- StatusAgenda passou a se ligar à Agenda por dependência, já que é apenas o tipo do atributo `status`.
- `notificar_acumulo()` foi marcado como método abstrato em ObservadorAgenda, e a Agenda ganhou `remover_observador()`.
- Foram documentadas as validações de dados, as exceções de domínio e os princípios SOLID aplicados.

**Pontos levados para decisão da equipe:**
- Regra de disparo do alerta de acúmulo e vínculo do Alerta com a Agenda (com Notificação).
- Adoção do SerializeMixin ou de outro mixin para cumprir a herança múltipla exigida.
- Alinhamento do diagrama de Quadro e Tarefa com a Banner e padronização da representação de chaves estrangeiras.
