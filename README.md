# 🍽️ Sistema de Gerenciamento de Restaurante

![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-success?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Firebase](https://img.shields.io/badge/Firebase-FFCA28?style=for-the-badge&logo=firebase&logoColor=black)

## 💻 Sobre o Projeto

Este projeto é um sistema de linha de comando (CLI) desenvolvido em Python para automatizar e gerenciar as principais operações de um restaurante. O sistema engloba um cardápio digital interativo, controle de status e reservas de mesas, além de um gerenciamento completo do ciclo de vida dos pedidos, desde o registro até o fechamento da conta.

> **Contexto Acadêmico:** Este projeto foi desenvolvido em grupo como avaliação da disciplina de **Fundamentos da Programação (1º Período)**. 

### 🧑‍💻 Minha Contribuição
Neste trabalho em equipe, **minha responsabilidade principal foi a integração do sistema com o banco de dados**. Atuei diretamente na linkagem entre a lógica estrutural (CRUD) do sistema em Python e o banco de dados na nuvem (Firebase Realtime Database), garantindo que a criação, leitura, atualização e remoção de pratos, mesas e pedidos fossem refletidas em tempo real.

---

## ⚠️ Aviso Importante sobre o Banco de Dados

> **O banco de dados original está desativado.** Como o projeto utilizava o plano gratuito do Firebase, o banco de dados foi desativado e qualquer link ou chave para esse banco foi removido do código logo após a apresentação final da disciplina para evitar possíveis problemas ou cobranças. Sendo assim, o código atual **não funcionará nativamente sem a configuração de um novo projeto Firebase** e a adição de um novo arquivo de credenciais JSON (referenciado no arquivo `config.py`).

---

## ✨ Funcionalidades

- **Gerenciamento de Cardápio:** Operações de CRUD completo (Criar, Ler, Atualizar, Deletar) para pratos e bebidas, armazenando nome, descrição, ingredientes, preço e categoria.
- **Controle de Mesas:** Cadastro de mesas com acompanhamento de status em tempo real (Disponível, Reservado, Ocupado, Indisponível).
- **Controle de Pedidos:** Registro de pedidos vinculados a uma mesa específica e aos pratos do cardápio, com a possibilidade de alterar os status (Criado, Em preparo, Entregue).
- **Fechamento de Conta (Checkout):** Geração do total a pagar com base na soma dos valores dos pratos pedidos em uma determinada mesa.
- **Menu Interativo:** Interface CLI amigável com menus aninhados para navegação entre as funções de Cardápio, Mesas e Pedidos.

## 🛠️ Tecnologias Utilizadas

- **Python 3:** Linguagem principal utilizada para construir a lógica, os menus de interação e o CRUD do sistema.
- **Firebase Realtime Database:** Banco de dados NoSQL em nuvem escolhido para o armazenamento persistente dos dados do restaurante.
- **Firebase Admin SDK (`firebase-admin`):** Biblioteca Python utilizada para estabelecer a comunicação segura entre a aplicação e o banco de dados via credenciais JSON.

## 📁 Estrutura de Arquivos

A arquitetura do projeto foi modularizada para separar as responsabilidades e organizar o código:

```text
📦 sistema-restaurante
 ┣ 📜 biblioteca.txt        # Dependências do projeto (firebase-admin)
 ┣ 📜 config.py             # Configuração e inicialização do Firebase Admin
 ┣ 📜 CRUD_Cardapio.py      # Lógica de banco de dados para os pratos
 ┣ 📜 CRUD_Mesas.py         # Lógica de banco de dados para as mesas
 ┣ 📜 CRUD_Pedidos.py       # Lógica de banco de dados para os pedidos e checkout
 ┣ 📜 Main.py               # Ponto de entrada do sistema (Menu CLI)
 ┗ 📜 README.md             # Documentação do projeto