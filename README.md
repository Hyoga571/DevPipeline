# DevPipeline 🚀

Projeto desenvolvido para demonstrar na prática a implementação de uma pipeline CI/CD utilizando GitHub Actions.

## 📌 Sobre o projeto

O DevPipeline é um site estático que utiliza automação para validar alterações no código e realizar sua publicação automaticamente.

## 🛠️ Tecnologias utilizadas

- HTML5
- CSS3
- JavaScript
- Python
- Git e GitHub
- GitHub Actions
- GitHub Pages

## ⚙️ Funcionamento da Pipeline

A pipeline é dividida em duas etapas principais:

### 1. Continuous Integration (CI)

- Identificação de alterações no repositório.
- Preparação do ambiente Python.
- Execução de testes automatizados.
- Validação da estrutura HTML.
- Verificação dos arquivos e elementos obrigatórios.

### 2. Continuous Deployment (CD)

- Executado após a aprovação dos testes.
- Preparação dos arquivos para publicação.
- Deploy automático utilizando GitHub Pages.

## 🧪 Testes automatizados

Os testes são desenvolvidos em Python utilizando:

- pathlib
- HTMLParser

O sistema verifica a existência dos arquivos principais, a estrutura HTML, as referências CSS e JavaScript e os elementos obrigatórios da página.

## 🌐 Publicação

O projeto utiliza GitHub Pages para disponibilizar o site na internet.

## 🎯 Objetivo acadêmico

Demonstrar conceitos de integração contínua, entrega contínua, automação de testes e versionamento de código.