# Aplicativo de Agenda: Agend.ae
### **Projeto Final 2026.2 — Disciplina Banco de Dados e Programação Orientada a Objetos**
######  _Atividade do Curso de Engenharia de Software, da Universidade Federal do Cariri (UFCA)_

---
## Equipe

| Nome | Usuário GitHub |
| :--- | :--- |
| Antônio Gabriel Sampaio | Gabrielsampp |
| José Alisson Dias Da Costa | Alisson014 |
| Maria Giovanna Siqueira da Silva | giovannasilva-bot |
| Tiago Pereira da Silva | tiagopds-dev |
| Vinicius Gabriel Oliveira Santos | viniciusgabrielos |
| Wellington Dantas Angelo | Angel0ps |

---
## Sobre o projeto

O **Aplicativo de Agenda** é um projeto desenvolvido como parte da disciplina de Programação Orientada a Objetos e da disciplina Banco de Dados, com o objetivo de criar um sistema de gerenciamento de atividades pessoais, permitindo que os usuários organizem seus compromissos, tarefas e lembretes de maneira prática e eficiente.

A aplicação consiste em um **backend desenvolvido em Python**, responsável por gerenciar os dados, controlar o acesso dos usuários e disponibilizar funcionalidades para a organização da rotina.

O sistema possui dois tipos de acesso: **Cliente** e **Administrador**.

### Funcionalidades / Requisitos

**Área do Cliente**
- Gerenciamento de agendas pessoais;
- Criação e organização de quadros;
- Cadastro, edição e gerenciamento de tarefas;
- Configuração de lembretes;
- Recebimento de alertas;
- Consulta ao histórico de atividades.

**Área do Administrador**
- Acompanhamento de métricas do sistema;
- Gerenciamento de administradores conforme seus níveis de acesso;
- Controle de permissões;
- Registro e auditoria de ações administrativas;
- Monitoramento de atividades e eventos de segurança.

## Problema a ser resolvido
Muitos alunos sentem a necessidade de melhorar seu gerenciamento de responsabilidades e tarefas, tornando sua rotina mais organizada para não se prejudicarem quanto aos estudos ou às responsabilidades pessoais. Um problema relatado inclusive por professores, ao perceberem que muitos estudantes concentram seus estudos às vésperas de atividades avaliativas, prejudicando sua evolução ao longo do semestre e diminuindo as notas dos mesmos.

## Objetivo
Dessa forma, o presente projeto se propõe a disponibilizar uma solução para mitigar tal problemática, na medida em que possibilita uma maneira intuitiva de organizar diferentes rotinas, propondo uma estrutura leve e com o incremento de notificações e lembretes. Além de permitir interação e design visual personalizados.

---
## Justificativa de complexidade
O projeto se propõe a desenvolver duas frentes de um sistema abrangente (Cliente e Admin), incorporando práticas reais de mercado:

- padrão de versionamento Gitflow (adaptado) e Conventional Commits;
- senhas armazenadas em hash;
- tokens de acesso (JWT);
- workflow de integração bem definido.

---
### Conceitos de Programação Orientada a Objetos

O desenvolvimento aplica conceitos fundamentais de POO, como:

- Classes e objetos;
- Encapsulamento;
- Herança;
- Abstração;
- Relacionamentos entre classes;
- Decoradores e reutilização de código.

---
### Tecnologias utilizadas

- **Python:** linguagem principal do projeto;
- **FastAPI:** desenvolvimento da API;
- **PostgreSQL:** gerenciamento do banco de dados;
- **JWT:** autenticação e controle de acesso;
- **Bcrypt:** proteção de senhas;
- **Pytest:** testes automatizados;
- **Ruff:** análise e padronização do código;
- **Mypy:** verificação de tipagem;
- **uv:** gerenciamento de dependências e ambiente do projeto.

---
### Modelagem do Banco de Dados
[Clique aqui para acessar o arquivo da modelagem](./docs/modelagem_bd/modelagem.md)

---
### Links de Contribuição Individual da Equipe (Diários)
- **Antônio Gabriel Sampaio:** [Clique aqui para acessar o arquivo](./docs/time/gabriel.md)
- **José Alisson Dias Da Costa:** [Clique aqui para acessar o arquivo](./docs/time/alisson.md)
- **Maria Giovanna Siqueira da Silva:** [Clique aqui para acessar o arquivo](./docs/time/giovanna.md)
- **Tiago Pereira da Silva:** [Clique aqui para acessar o arquivo](./docs/time/tiago.md)
- **Vinicius Gabriel Oliveira Santos:** [Clique aqui para acessar o arquivo](./docs/time/vinicius.md)
- **Wellington Dantas Angelo:** [Clique aqui para acessar o arquivo](./docs/time/wellington.md)

---
