# Acompanhamento de Responsabilidades:

> José Alisson Dias da Costa | Alisson014

# POO:

## 01 - Modelagem do domínio de usuário:
Realizei a modelagem uml e descrição referentes ao domínio de usuário.

**Mapeei as classes:**
- Usuario(ABC)
- Cliente(Usuario);
- Admin(Usuario)
- NivelAcesso:
- Permissao:

**Além disso alinhei a proposição do padrão de projeto Decorator.**
- Será utilizado para aplicar o controle de acesso de usuários e autenticação.
- Desacopla essa verificação da responsabilidade das rotas.
- Permite reutilização de códido e organização.
- Além do princípio SOLID SRP.

## 02 - Revisão da modelagem do domínio de usuário:
Realizei a revisão da modelagem inicial do sistema, sincronizando o presente domínio com as demais partes do sistema.

**Mapeei as classes:**
- Alinhei os relacionamentos entre as classes.
- A descrição do Enum TipoNivelAcesso.
- Alinhei o comportamento do Decorator `@log_register`

---

<br>
<br>

# BD:

## 01 - Modelagem do domínio de Usuario:

**Mapeei as entidades:** (com seus respectivos atributos)
- Cliente;
- Admin;
- NivelAcesso;
- Permissao;

**Mapeei os relacionamentos:**
- `Admin (1, 1)` **---< Possui >---** `(0, N) NivelAcesso`
- `NivelAcesso (0, N)` **---< Libera >---** `(0, N) Permissao`

**Mapeei os atributos para compor o esquema relacional:**
- Apliquei o algoritmo de 7 etapas aprendido em sala de aula;
- Mapeei as relações com suas respectivas chaves entrangeiras e primárias;
- Também registrei notações técnicas quanto a dados obrigatórios (Not Null / NN) e valores padrão (Default = / DF =)

**Foi gerado o arquivo [usuario.md](../modelagem_bd/usuario.md) contendo:**
- DER;
- ER;
- MER textual
- Registros da Normalização (até 3FN)
- Consultas em Linguagem natural que o sistema deve responder.

## 02 - Revisão da modelagem gerada:

Foi realizada uma revisão da modelagem gerada:
- Aplicando correção de detalhes descritivos e gramaticais.

Além disso também auxiliei na revisão de outros domínios.
- Através da análise de pull requests

## 03 - Integração das atividades no arquivo geral:

Foi realizada a integração dos artefatos referentes ao domínio que esteve sob minha responsabilidade:

**Foi integrado ao arquivo [modelagem.md](../modelagem_bd/modelagem.md):**
> O domínio considerado refere-se a **Usuario**
- Registro dos requisitos esperados;
- Resumo descritivo do domínio;
- Preenchimento da amostra mínima referente ao domínio.
