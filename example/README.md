# Demonstração de Deploy, Update e Rollback

Este projeto contém três versões da mesma stack:

- `docker-compose.v1.yml`: primeiro deploy
- `docker-compose.v2.yml`: atualização da API que quebra o contrato do frontend
- `docker-compose.v3.yml`: versão corrigida da API

## Stack
- Frontend: aplicação Flask que serve um dashboard HTML
- API: aplicação Flask que expõe `/dashboard`
- Database: PostgreSQL com dados de exemplo pré-carregados

## Executar a versão 1
```bash
docker compose -f docker-compose.v1.yml up --build
```

Frontend:
- http://localhost:5000

API:
- http://localhost:8000/dashboard

## Atualizar para a versão 2
```bash
docker compose -f docker-compose.v2.yml up --build
```

Resultado esperado:
- A API continua respondendo
- O frontend falha porque o contrato da resposta mudou

## Avançar para a versão 3
```bash
docker compose -f docker-compose.v3.yml up --build
```

Resultado esperado:
- O frontend volta a funcionar
- A API mantém a estrutura de resposta corrigida
