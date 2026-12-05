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

