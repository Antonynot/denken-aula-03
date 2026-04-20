# Exercícios de Docker Compose com Portainer

Este material foi preparado para atividades práticas de gerenciamento de containers usando Docker Compose e Portainer.

## Objetivo geral

O objetivo dos exercícios é fazer com que o aluno:

- analise a estrutura de uma aplicação distribuída em múltiplos serviços
- construa o arquivo `docker-compose.yml` por conta própria
- publique a stack no Portainer
- valide o funcionamento dos serviços
- aplique boas práticas básicas de operação, conectividade, persistência e saúde dos containers

Importante: os arquivos de aplicação já estão prontos. O foco do exercício não é programar os serviços, e sim orquestrar e operar corretamente cada solução.

## Organização do material

- `exercise1/` → Frontend + API + PostgreSQL
- `exercise2/` → API + Worker + PostgreSQL
- `exercise3/` → Frontend + API (3 versões) + PostgreSQL

Cada pasta contém os scripts e Dockerfiles necessários para a construção das imagens. O aluno deve montar o `docker-compose.yml` e fazer o deploy da stack no Portainer.

# Exercício 1 — Painel de Status de Produção

## Enunciado

Uma equipe recebeu três componentes já implementados:

- um frontend
- uma API
- um banco PostgreSQL

A API consulta o banco e retorna o status das estações de produção. O frontend consome essa API e exibe as informações em tela.

Seu trabalho é montar uma stack no Portainer para publicar essa aplicação.

## O que deve ser feito

O aluno deve criar um `docker-compose.yml` que:

- construa a imagem do frontend a partir da pasta `frontend`
- construa a imagem da API a partir da pasta `api`
- utilize a imagem oficial do PostgreSQL
- inicialize o banco com o script `db/init.sql`
- exponha o frontend no navegador
- garanta comunicação entre frontend, API e banco
- configure persistência para o PostgreSQL
- defina variáveis de ambiente corretamente
- configure política de reinício apropriada
- adicione healthcheck para os serviços principais

## Variáveis de ambiente esperadas

### Serviço `api`
- `DB_HOST=postgres`
- `DB_NAME=factorydb`
- `DB_USER=postgres`
- `DB_PASSWORD=postgres`

### Serviço `frontend`
- `API_URL=http://localhost:5000/api/status`

### Serviço `postgres`
- `POSTGRES_DB=factorydb`
- `POSTGRES_USER=postgres`
- `POSTGRES_PASSWORD=postgres`

## Sugestão de healthcheck

### Frontend
Usar um teste HTTP local:
```bash
python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/', timeout=3)"
```

### API
Usar um teste HTTP local:
```bash
python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/api/status', timeout=3)"
```

### PostgreSQL
Usar o comando:
```bash
pg_isready -U postgres -d factorydb
```

## Critério de sucesso

- frontend acessível no navegador
- API respondendo corretamente
- dados vindos do banco
- persistência funcional
- todos os serviços saudáveis

# Exercício 2 — Monitor de Jobs com Worker

## Enunciado

Você recebeu uma solução com três componentes:

- uma API que lista jobs processados
- um worker que grava jobs periodicamente no banco
- um banco PostgreSQL

O worker não possui interface visual. Ele roda em segundo plano e deve continuar funcionando mesmo em caso de falha transitória.

Seu trabalho é montar a stack no Portainer.

## O que deve ser feito

O aluno deve criar um `docker-compose.yml` que:

- construa a imagem da API a partir da pasta `api`
- construa a imagem do worker a partir da pasta `worker`
- utilize PostgreSQL como banco
- inicialize o banco com o script `db/init.sql`
- exponha a API externamente
- garanta que o worker consiga gravar no banco continuamente
- configure volume persistente
- configure reinício automático
- adicione healthcheck ao banco e à API

## Variáveis de ambiente esperadas

### Serviço `api`
- `DB_HOST=postgres`
- `DB_NAME=jobsdb`
- `DB_USER=postgres`
- `DB_PASSWORD=postgres`

### Serviço `worker`
- `DB_HOST=postgres`
- `DB_NAME=jobsdb`
- `DB_USER=postgres`
- `DB_PASSWORD=postgres`

### Serviço `postgres`
- `POSTGRES_DB=jobsdb`
- `POSTGRES_USER=postgres`
- `POSTGRES_PASSWORD=postgres`

Importante: nos scripts atuais do exercício 2, há valores fixos no código para `jobsdb`, `postgres` e `postgres`. O ideal é que o aluno evolua a solução para usar variáveis de ambiente também no worker e na API.

## Sugestão de healthcheck

### API
Usar um teste HTTP local:
```bash
python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/api/jobs', timeout=3)"
```

### Worker
Como o worker não expõe endpoint HTTP, duas abordagens são aceitáveis:
1. considerar apenas `restart: unless-stopped` e monitorar logs
2. opcionalmente adaptar o serviço para gerar um arquivo de batimento e usar:
```bash
test -f /tmp/worker_heartbeat
```

Para esta atividade, o healthcheck do worker pode ser tratado como opcional.

### PostgreSQL
Usar o comando:
```bash
pg_isready -U postgres -d jobsdb
```

## Critério de sucesso

- API acessível externamente
- worker inserindo registros periodicamente
- banco persistindo dados
- conectividade correta entre os serviços

# Exercício 3 — Deploy, Update e Rollback

## Enunciado

Você recebeu um sistema com:

- um frontend
- uma API
- um banco PostgreSQL

A API possui três versões:

- `api-v1` → versão estável inicial
- `api-v2` → versão com quebra de contrato
- `api-v3` → versão corrigida

O frontend espera receber a resposta em um formato específico. Na versão 2 da API, esse contrato muda e o frontend passa a exibir erro.

Seu trabalho é montar a stack inicial e depois operar o ciclo de vida do serviço usando o Portainer.

## O que deve ser feito

### Etapa 1 — Deploy inicial
Criar um `docker-compose.yml` usando:
- `frontend`
- `api-v1`
- `postgres`

A stack deve:
- expor o frontend
- conectar o frontend à API
- conectar a API ao banco
- usar persistência no banco
- usar variáveis de ambiente adequadas
- aplicar healthcheck na API e no banco

### Etapa 2 — Update com falha
Editar a stack no Portainer e trocar a API de `api-v1` para `api-v2`.

O aluno deve:
- reaplicar a stack
- validar o comportamento do sistema
- identificar a quebra do frontend
- analisar logs e sintomas

### Etapa 3 — Rollback ou correção
O aluno deve:
- fazer rollback para `api-v1`
  ou
- atualizar para `api-v3`

Depois, deve validar que o sistema voltou a funcionar.

## Variáveis de ambiente esperadas

### Serviço `frontend`
- `API_URL=http://localhost:5000/api/products`

### Serviço `api`
- `DB_HOST=postgres`
- `DB_NAME=productsdb`
- `DB_USER=postgres`
- `DB_PASSWORD=postgres`

### Serviço `postgres`
- `POSTGRES_DB=productsdb`
- `POSTGRES_USER=postgres`
- `POSTGRES_PASSWORD=postgres`

## Sugestão de healthcheck

### Frontend
Usar um teste HTTP local:
```bash
python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/', timeout=3)"
```

### API
Usar um teste HTTP local:
```bash
python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/api/products', timeout=3)"
```

### PostgreSQL
Usar o comando:
```bash
pg_isready -U postgres -d productsdb
```

## Critério de sucesso

- deploy inicial funcional
- identificação correta do problema introduzido na versão 2
- rollback ou correção executados com sucesso
- frontend voltando a responder corretamente

# Requisitos mínimos esperados no docker-compose.yml

Em todos os exercícios, recomenda-se que o aluno utilize:

- `services`
- `networks`
- `volumes` quando houver banco
- `environment`
- `depends_on`
- `restart: unless-stopped`

Quando possível, também usar:

- `healthcheck`
- `depends_on` condicionado ao serviço saudável

# Observações para uso no Portainer

## Build das imagens
Como os diretórios possuem `Dockerfile`, o aluno pode montar stacks que utilizem `build:` apontando para cada pasta, caso o ambiente do Portainer tenha acesso ao contexto de build.

## Se o ambiente não permitir build local
Caso o Portainer não consiga construir as imagens a partir das pastas locais, o instrutor pode:

- gerar previamente as imagens
- publicá-las em um registry
- ou fornecer um ambiente em que os builds locais estejam disponíveis

## Inicialização do banco
Para o PostgreSQL, o script `db/init.sql` deve ser montado em:
`/docker-entrypoint-initdb.d/init.sql`

# Entregáveis esperados do aluno

Para cada exercício, o aluno deve entregar:

- o `docker-compose.yml`
- um breve relato do que configurou
- evidências de funcionamento no Portainer
- logs ou capturas que mostrem a validação
- no exercício 3, uma explicação do erro de update e da estratégia de rollback

# Dica final

O foco destes exercícios é desenvolver a mentalidade de operação:

- entender a arquitetura
- montar a orquestração
- validar saúde
- diagnosticar falhas
- operar mudanças com segurança
