# 🏰 MuraForte - Plataforma de Perfis e Ecossistema Digital

![Django](https://img.shields.io/badge/Django-5.1-092E20?style=for-the-badge&logo=django)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.15-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)

O **MuraForte** é um ecossistema digital robusto construído sobre a arquitetura Django moderna. Ele oferece gerenciamento unificado de perfis de usuário, criação e curadoria de conteúdos, integrações sociais, eventos, métricas analíticas, inteligência artificial e logs auditáveis de segurança.

---

## 📋 Sumário
- [Arquitetura de Aplicações](#-arquitetura-de-aplicações)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Pré-requisitos e Instalação](#-pré-requisitos-e-instalação)
- [Variáveis de Ambiente](#-variáveis-de-ambiente)
- [Comandos Úteis de Desenvolvimento](#-comandos-úteis-de-desenvolvimento)
- [Integração com Git & GitHub](#-integração-com-git--github)

---

## 🏗️ Arquitetura de Aplicações

O projeto é estruturado em módulos independentes localizados em `apps/`:

| Módulo | Descrição |
| :--- | :--- |
| **`apps.accounts`** | Modelo de usuário customizado (`accounts.User`), autenticação e gerenciamento de permissões |
| **`apps.profiles`** | Perfis públicos, biografias, configurações de conta, fotos de capa e avatares |
| **`apps.contents`** | Gerenciamento de artigos, posts, cursos e materiais informativos |
| **`apps.social`** | Recursos de interatividade: conexões, seguidores, comentários, curtidas e compartilhamentos |
| **`apps.events`** | Agendamento, inscrições e gestão de eventos e workshops |
| **`apps.notifications`** | Sistema central de notificações em tempo real e por e-mail |
| **`apps.analytics`** | Rastreamento de métricas, acessos, tráfego e engajamento |
| **`apps.ads`** | Gestão de anúncios, banners e campanhas patrocinadas |
| **`apps.ai_engine`** | Motor de recomendação, otimização de conteúdo e recursos com inteligência artificial |
| **`apps.security_logs`** | Registro de auditoria, logs de acesso, detecção de anomalias e segurança |

---

## 🛠️ Tecnologias Utilizadas

- **Framework**: Django 5.1
- **API REST**: Django REST Framework (DRF) + SimpleJWT
- **Banco de Dados**: SQLite (Desenvolvimento) / PostgreSQL ou MySQL (Produção)
- **Painel Administrativo**: Django Unfold Admin UI
- **Cache & Fila Assíncrona**: Redis + Celery
- **Gerenciamento de Ambiente**: Python-dotenv

---

## 🚀 Pré-requisitos e Instalação

### 1. Clonar o repositório
```bash
git clone https://github.com/SEU-USUARIO/muraforte.git
cd muraforte
```

### 2. Criar e ativar o ambiente virtual
```bash
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Linux/macOS
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto com o seguinte conteúdo:
```env
DEBUG=True
SECRET_KEY=sua-chave-secreta-aqui
ALLOWED_HOSTS=*
```

### 5. Executar as migrações do banco de dados
```bash
python manage.py migrate
```

### 6. Iniciar o servidor de desenvolvimento
```bash
python manage.py runserver
```
Acesse a aplicação em `http://127.0.0.1:8000/`.

---

## ⚙️ Comandos Úteis de Desenvolvimento

- **Verificação do Sistema**: `python manage.py check`
- **Criar Migrações**: `python manage.py makemigrations`
- **Aplicar Migrações**: `python manage.py migrate`
- **Criar Superusuário (Admin)**: `python manage.py createsuperuser`
- **Executar Testes**: `python manage.py test`

---

## 📦 Integração com Git & GitHub Desktop

### Usando o GitHub Desktop:
1. Abra o **GitHub Desktop**.
2. Clique em **File > Add local repository...** e escolha a pasta `c:\muraforte`.
3. Escreva um resumo no campo **Summary** (ex: `feat: auditoria inicial e estrutura do projeto MuraForte`).
4. Clique em **Commit to main**.
5. Clique em **Publish repository** para enviar ao GitHub.

### Usando Linha de Comando (Git CLI):
```bash
git add .
git commit -m "feat: auditoria inicial do projeto MuraForte"
git remote add origin https://github.com/SEU-USUARIO/muraforte.git
git branch -M main
git push -u origin main
```
