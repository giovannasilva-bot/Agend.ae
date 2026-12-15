# Domínio de Usuário

> **Escopo:**   
> Domínio de Usuário (Clientes, Administradores, Níveis de Acesso e Permissões)

---

<br>
<br>

# DER:

![DER Usuario](../assets/DER_usuario.png)

<br>
<br>

# Esquema Relacional:

![ER Usuario](../assets/ER_usuario.png)

<br>
<br>

# MER textual

## Visão geral:

O **Domínio de Usuário** descreve como a plataforma **Agend.ae** organiza, identifica e controla as pessoas que utilizam o sistema. Existem dois perfis completamente independentes de usuários:

1. **Clientes:** Pessoas que utilizam o aplicativo no dia a dia para organizar suas rotinas com tarefas, quadros e agendas pessoais.
2. **Administradores:** Moderadores responsáveis por acompanhar o funcionamento da plataforma e gerenciar permissões administrativas.

Para garantir segurança e organização, o acesso dos administradores às funcionalidades internas é controlado por **Níveis de Acesso** e **Permissões** específicas.

## Entidades e Atributos

### Cliente
Representa o usuário final do aplicativo.

* **Identificador (`id`):** Código numérico único que identifica cada cliente no sistema (chave primária).
* **E-mail (`email`):** Obrigatório e exclusivo de cada cliente.
* **Nome (`nome`):** Nome completo ou de exibição do cliente (obrigatório).
* **Imagem de Perfil (`imagem_perfil`):** Foto ou avatar opcional escolhido pelo cliente.
* **Data de Criação (`data_criacao`):** Registro obrigatório da data e hora em que a conta foi criada.
* **Data de Atualização (`data_atualizacao`):** Registro opcional da última vez em que os dados do cadastro foram modificados.
* **Senha Criptografada (`senha_hash`):** Senha de acesso obrigatória, armazenada de forma protegida (criptografada) para segurança do usuário.
* **Status Ativo (`ativo`):** Indicador obrigatório que informa se a conta está ativa ou inativa. Por padrão, toda conta nasce ativa (`verdadeiro`).
* **Data de Nascimento (`data_nascimento`):** Data obrigatória informada pelo cliente no cadastro.
* **Idade (`idade`):** Informação calculada automaticamente pelo sistema a partir da data de nascimento, sem necessidade de ser digitada ou armazenada separadamente.


### Admin (Administrador)
Representa o moderador / gestor da plataforma.

* **Identificador (`id`):** Código numérico único que identifica cada administrador (chave primária).
* **E-mail (`email`):** Obrigatório e exclusivo de cada administrador.
* **Nome (`nome`):** Nome do administrador (obrigatório).
* **Imagem de Perfil (`imagem_perfil`):** Foto ou avatar opcional do administrador.
* **Data de Criação (`data_criacao`):** Registro obrigatório de quando o cadastro administrativo foi criado.
* **Data de Atualização (`data_atualizacao`):** Registro opcional da última alteração feita no perfil do administrador.
* **Senha Criptografada (`senha_hash`):** Senha obrigatória armazenada de forma protegida.
* **Status Ativo (`ativo`):** Indicador obrigatório que define se o administrador pode operar no sistema. Por padrão, nasce ativo (`verdadeiro`). Caso seja marcado como inativo, o admin perde imediatamente acesso às suas permissões.
* **Último Acesso (`ultimo_acesso`):** Registro opcional da data e hora da última vez em que o administrador entrou na plataforma.

### Nível de Acesso (`NivelAcesso`)
Representa um perfil ou categoria de autoridade atribuída aos administradores (no sistema serão definidos os cargos: *Leitor*, *Analista* e *Master*, para interação com o ambiente de testes), definindo o que cada grupo pode fazer.

* **Identificador (`id`):** Código numérico único do nível de acesso (chave primária).
* **Nome (`nome`):** Título obrigatório e exclusivo do nível de acesso (não existem dois níveis com o mesmo nome).

### Permissão (`Permissao`)
Representa uma autorização específica para executar determinada ação ou acessar um recurso administrativo na plataforma (por exemplo: suspender um administrador ou consultar métricas).

* **Identificador (`id`):** Código numérico único da permissão (chave primária).
* **Chave (`chave`):** Código identificador obrigatório e exclusivo da permissão no sistema (ex.: `admin.suspender`).
* **Descrição (`descricao`):** Explicação textual obrigatória que descreve claramente o que aquela permissão autoriza fazer.

<br>
<br>

## Relacionamentos e Cardinalidades
> Apenas entre as entidades deste mesmo domínio, demais relações estão presentes no diagrama geral.
### Relacionamento entre Administrador e Nível de Acesso (`Possui`)
* **Descrição:** Todo administrador deve estar vinculado a um nível de acesso para que o sistema saiba quais ações ele pode realizar.
* **Cardinalidade:**
  * Um **Administrador** possui **exatamente 1** **Nível de Acesso** — cardinalidade `(1, 1)`.
  * Um **Nível de Acesso** pode estar associado a **zero ou vários Administradores** — cardinalidade `(0, N)`.
* **Regra Prática:** Não é possível cadastrar um administrador sem atribuir-lhe um nível de acesso, mas é perfeitamente possível criar um novo nível de acesso antes de vinculá-lo a qualquer administrador.


### Relacionamento entre Nível de Acesso e Permissão (`Libera`)
* **Descrição:** Define quais permissões específicas são concedidas por cada nível de acesso.
* **Cardinalidade:**
  * Um **Nível de Acesso** pode liberar **zero ou várias Permissões** — cardinalidade `(0, N)`.
  * Uma **Permissão** pode estar vinculada a **zero ou vários Níveis de Acesso** — cardinalidade `(0, N)`.
* **Implementação Relacional (`NivelAcesso_Libera_Permissao`):** Como um nível pode ter várias permissões e uma mesma permissão pode servir a vários níveis, o modelo relacional utiliza uma tabela associativa intermediária (`NivelAcesso_Libera_Permissao`) que registra cada par válido entre um nível de acesso (`nivel_acesso_id`) e uma permissão (`permissao_id`).

<br>
<br>

## Regras de Negócio e Restrições de Integridade

1. **Unicidade de Identificadores Naturais:** Os atributos `email` (tanto em `Cliente` quanto em `Admin`), `nome` (em `NivelAcesso`) e `chave` (em `Permissao`) possuem restrição de unicidade, não admitindo valores duplicados.
2. **Controle de Estado (`ativo`):** Usuários (`Cliente` ou `Admin`) marcados com `ativo = falso` ficam impedidos de realizar operações de alteração no sistema. No caso de `Admin`, a inativação revoga imediatamente todas as permissões associadas ao seu nível de acesso.
3. **Derivação de Idade:** O atributo `idade` de `Cliente` existe apenas no nível conceitual (DER) como atributo derivado, devendo ser obtido em tempo de execução a partir de `data_nascimento`.
4. **Fronteiras de Domínio (Referência):**
   - Cada `Cliente` relaciona-se com `Agenda` `(1:N)` e `HCliente` `(1:1)`, propagando exclusão em cascata.
   - Cada `Admin` relaciona-se com `HAdmin` `(1:1)`, mantendo o histórico persistido mesmo em caso de remoção do administrador.

<br>
<br>

# Normalização:

## 1FN:
Atomicidade verificada de todos os atributos.

**Justificativa:** como não há nenhum atributo multivalorado ou composto neste domínio, a primeira versão da modelagem foi concebida naturalmente em coerência com a primeira forma normal.

## 2FN:
Ausência de dependência funcional parcial e coerência com a **1FN**

**Justificativa:** como há apenas uma chave composta modelada no respectivo domínio, não há possibilidade de haver dependência funcional parcial nas demais. A exceção se encontra na Tabela associativa entre NivelAcesso e Permissao, onde não há dependência funcional parcial devido a não haver atributos não chave na relação.


## 3FN:
Ausência de dependência funcional transitiva e conformidade com a **2FN**

**Justificativa:** nenhum atributo não chave determina unicamente um outro atributo não chave.

**Exemplo de um caso ruim:** se Admin possuísse o atributo `nivel_acesso_nome`, seria um exemplo de dependência funcional transitiva, pois Admin.id definiria `nivel_acesso_id` e este, por sua vez, `nivel_acesso_nome`, invalidando a `3FN`.

<br>
<br>

# Consultas em Linguagem Natural:

_Desejo encontrar todos os Admins de nível de acesso ANALISTA cujo último acesso foi ontem._
  - Tabelas utilizadas: Admin e NivelAcesso
  - Basta consultar a tabela Admin e retornar os admins cujo atributo ultimo_acesso é a data de ontem e cujo nivel_acesso_id se refere a ANALISTA (sendo que essa verificação é feita por uma junção de consulta com a tabela NivelAcesso).

_Dada uma permissão específica, desejo saber qual(is) admin(s) realizaram a funcionalidade protegida no dia de seu último acesso._
  - Tabelas utilizadas: LogAdmin e Admin.
  - Consulta-se **LogAdmin**, buscando `permissao_chave` e pelas tuplas com `status_sucesso` (`true`).
  - A partir das tuplas/linhas de **LogAdmin**, consulta-se a tabela **Admin** (`LogAdmin.id_admin` = `Admin.id`) e busca-se as linhas cuja coluna `ultimo_acesso` (extraindo a data) correspondem com a data de registro do **LogAdmin** (`data_hora`).

_Desejo saber o último Admin com nível de acesso ANALISTA que realizou uma `historico.consultar_por_id`_
  - Tabelas utilizadas: LogAdmin, Admin e NivelAcesso
  - Consulta-se **LogAdmin**, buscando por `permissao_chave` da permissão específica e pelas tuplas com `status_sucesso` = `true`.
  - Realiza-se uma consulta à tabela **Admin** e seleciona-se as linhas cuja coluna `nivel_acesso_id` corresponde ao `id` que define ANALISTA (`Admin.nivel_acesso_id` = `NivelAcesso.id` E `NivelAcesso.nome` = 'ANALISTA').
  - É retornada a tupla de **Admin** que se relaciona à linha de **LogAdmin** com atributo `data_hora` mais recente (ou seja, ordenando por `data_hora` decrescente).
