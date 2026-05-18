# DevOps Cloud API

Projeto desenvolvido para a disciplina **DevOps na Prática**, com foco na aplicação dos principais conceitos de DevOps, incluindo integração contínua (CI), automação de testes, conteinerização com Docker e Infraestrutura como Código (IaC) utilizando Terraform.

---

# Objetivo do Projeto

O objetivo deste projeto é demonstrar a implementação de práticas modernas de DevOps por meio da criação de uma API REST simples utilizando FastAPI, integrada a um pipeline automatizado de integração contínua com GitHub Actions e preparada para execução em containers Docker.

Além disso, o projeto utiliza Terraform para provisionamento automatizado de infraestrutura em ambiente AWS, aplicando os conceitos de Infraestrutura como Código (IaC).

---

# Tecnologias Utilizadas

* Python 3.13
* FastAPI
* Pytest
* GitHub Actions
* Docker
* Terraform
* AWS Provider
* Uvicorn

---

# Estrutura do Projeto

```text
devops-cloud-api/
│
├── app/
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── terraform/
│   ├── provider.tf
│   ├── variables.tf
│   ├── main.tf
│   └── outputs.tf
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Funcionalidades da API

A aplicação possui os seguintes endpoints:

| Endpoint  | Descrição                       |
| --------- | ------------------------------- |
| `/`       | Endpoint principal da aplicação |
| `/health` | Verificação de saúde da API     |
| `/status` | Status da aplicação             |

---

# Integração Contínua (CI)

O projeto utiliza GitHub Actions para automação do pipeline de Integração Contínua.

O workflow executa automaticamente:

* Configuração do ambiente Python;
* Instalação das dependências;
* Execução dos testes automatizados;
* Validação da aplicação.

O pipeline é executado automaticamente a cada novo push realizado no repositório.

---

# Testes Automatizados

Os testes foram implementados utilizando Pytest.

Os testes verificam:

* funcionamento do endpoint principal;
* verificação de saúde da API;
* status da aplicação.

Para executar os testes localmente:

```bash
python -m pytest
```

---

# Docker

A aplicação foi conteinerizada utilizando Docker, permitindo maior portabilidade e padronização do ambiente de execução.

## Build da imagem Docker

```bash
docker build -t devops-cloud-api .
```

## Execução do container

```bash
docker run -d -p 8000:8000 --name devops-api devops-cloud-api
```

## Acesso à aplicação

```text
http://localhost:8000
```

## Documentação Swagger

```text
http://localhost:8000/docs
```

---

# Infraestrutura como Código (Terraform)

O projeto utiliza Terraform para automatizar o provisionamento de infraestrutura em ambiente AWS.

Os scripts implementam:

* VPC;
* Subnet pública;
* Security Group;
* Regras de acesso HTTP e SSH.

## Inicialização do Terraform

```bash
terraform init
```

## Validação dos scripts

```bash
terraform validate
```

## Planejamento da infraestrutura

```bash
terraform plan
```

---

# Execução Local da Aplicação

## Criar ambiente virtual

```bash
python -m venv .venv
```

## Ativar ambiente virtual

### Windows

```bash
.venv\Scripts\activate
```

## Instalar dependências

```bash
pip install -r requirements.txt
```

## Executar aplicação

```bash
python -m uvicorn app.main:app --reload
```

---

# Estrutura DevOps Implementada

O projeto contempla os principais conceitos abordados na disciplina:

* Versionamento de código com GitHub;
* Integração Contínua (CI);
* Automação de testes;
* Conteinerização;
* Infraestrutura como Código;
* Automação de processos;
* Padronização de ambientes.

---

# Resultados Obtidos

Durante o desenvolvimento do projeto foi possível:

* automatizar a execução de testes;
* implementar pipeline CI funcional;
* executar a aplicação em containers Docker;
* estruturar infraestrutura em Terraform;
* aplicar práticas modernas de DevOps.

---

# Autor

**Eduardo Paz Dalla Porta**
Disciplina: DevOps na Prática

LinkedIn: www.linkedin.com/in/eduardo-dalla-porta
GitHub: https://github.com/eduardodallaporta
