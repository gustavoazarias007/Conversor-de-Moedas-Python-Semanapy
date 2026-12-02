# Conversor de Moedas Semanapy

##  Conversor de Moedas em Python

Um conversor de moedas desenvolvido em **Python**, que utiliza uma API gratuita para consultar cotações e realizar conversões entre diferentes moedas em tempo real, conforme as taxas disponibilizadas pela API.

Este projeto foi desenvolvido como parte do desafio **Semanapy**, com o objetivo de praticar programação, aprimorar a lógica de desenvolvimento e aplicar conceitos da linguagem Python na construção de uma aplicação funcional.

##  Funcionalidades

- **Conversão de moedas:** permite converter valores entre diferentes moedas disponíveis na API.
- **Consulta de cotações:** busca taxas de conversão atualizadas através de uma API externa.
- **Listagem de moedas:** exibe as moedas disponíveis na base de dados.
- **Busca de moedas:** permite pesquisar moedas utilizando parte do nome ou código.
- **Validação de valores:** impede a utilização de valores inválidos ou menores ou iguais a zero.
- **Cache em memória:** armazena temporariamente as taxas consultadas para evitar requisições repetidas durante a execução.
- **Tratamento de erros:** identifica problemas de conexão, dados inválidos e moedas não encontradas.
- **Formatação de valores:** apresenta os resultados utilizando formatação numérica brasileira.

##  Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **JSON:** utilizado para interpretar os dados recebidos pela API.
- **urllib:** biblioteca nativa do Python utilizada para realizar requisições HTTP.
- **Currency API:** serviço externo utilizado para consultar as cotações das moedas.

##  Como funciona?

O programa possui um menu interativo que permite ao usuário escolher entre três opções:

**1. Converter moeda**

O usuário informa:
- Código da moeda de origem (ex.: BRL, USD, EUR).
- Código da moeda de destino (ex.: USD, BRL, JPY).
- Valor que deseja converter.

O sistema consulta a cotação correspondente, realiza o cálculo e apresenta o resultado da conversão, incluindo a data da cotação disponibilizada pela API.

**2. Listar / Buscar moedas**

Exibe as moedas disponíveis na base de dados.

Também permite realizar pesquisas utilizando parte do nome ou código da moeda, facilitando a localização de uma moeda específica.

**3. Sair**

Encerra a execução do programa.

##  Integração com API

O projeto utiliza a [Currency API](https://github.com/fawazahmed0/currency-api) para obter informações sobre as moedas e suas respectivas taxas de conversão.

São utilizadas duas fontes alternativas para as consultas:

- jsDelivr CDN.
- Cloudflare Pages.

Caso a primeira fonte apresente problemas de conexão ou resposta, o sistema tenta utilizar a segunda automaticamente.

Os dados recebidos são processados no formato JSON.

##  Conceitos de programação aplicados

Durante o desenvolvimento, foram trabalhados conceitos importantes da programação:

- Criação e utilização de funções.
- Estruturas condicionais (`if`, `elif` e `else`).
- Estruturas de repetição (`while` e `for`).
- Manipulação de dicionários.
- Manipulação e conversão de dados.
- Consumo de APIs e requisições HTTP.
- Tratamento de exceções (`try` e `except`).
- Organização e modularização do código.
- Validação de entradas do usuário.
- Implementação de cache em memória.

##  Requisitos

Para executar o projeto, você precisa de:

- Python 3.9 ou superior.
- Conexão com a internet.
- Um editor de código, como Visual Studio Code (opcional).

**Observação:** o projeto utiliza bibliotecas nativas do Python, não sendo necessária a instalação de dependências externas.

##  Como executar

**1. Clone o repositório:**

```bash
git clone https://github.com/SEU-USUARIO/conversor-de-moedas-python.git
```

**2. Entre na pasta do projeto:**

```bash
cd conversor-de-moedas-python
```

**3. Execute o programa:**

```bash
python main.py
```

Dependendo da configuração do seu sistema, também pode ser necessário utilizar:

```bash
python3 main.py
```

##  Estrutura do projeto

```text
conversor-de-moedas-python/
│
├── main.py
│
└── README.md
```

##  Objetivo do projeto

Este projeto faz parte de uma iniciativa pessoal de aprendizado prático, buscando desenvolver habilidades em Python, fortalecer a lógica de programação e adquirir experiência na construção de aplicações funcionais.

A proposta do desafio Semanapy é desenvolver um projeto por dia, explorando diferentes possibilidades e aplicando os conhecimentos adquiridos ao longo da jornada de aprendizado.

**Este é apenas o primeiro passo de muitos projetos que ainda estão por vir!** 🚀

---

**Desenvolvido durante o desafio Semanapy.**

💻 Linguagem: Python

📌 Projeto de aprendizado e desenvolvimento pessoal.
