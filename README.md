# Agenda de Atendimento (Python + SQLite)

Projeto de estudo de **Estefany Mariane de Sousa Costa**, estudante de Análise e
Desenvolvimento de Sistemas, unindo minha experiência com atendimento e
agendamento de consultas ao que estou aprendendo em Python e banco de dados.

> Todos os nomes e dados são fictícios. Não é um sistema de hospital.

## O que ele faz
- Cadastra agendamentos (paciente, profissional, data e horário)
- Impede dois agendamentos no mesmo horário com o mesmo profissional
- Lista os agendamentos do dia e permite cancelar

## Como rodar
```bash
python agenda.py
```
Sem instalar nada: usa só a biblioteca padrão do Python (`sqlite3`).

## O que aprendi / próximos passos
- [ ] Criar tabelas e fazer INSERT/SELECT/UPDATE com SQLite
- [ ] Validar data e horário digitados
- [ ] Adicionar busca por paciente
- [ ] Fazer uma telinha simples em HTML/JavaScript
