"""Agenda de atendimento — projeto de estudo em Python + SQLite.

Dados fictícios, só para praticar: cadastrar, listar e buscar agendamentos.
Uso:  python agenda.py
"""
import sqlite3
from datetime import date

DB = "agenda.db"


def conectar():
    con = sqlite3.connect(DB)
    con.execute(
        """CREATE TABLE IF NOT EXISTS agendamentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paciente TEXT NOT NULL, profissional TEXT NOT NULL,
        data TEXT NOT NULL, horario TEXT NOT NULL, status TEXT DEFAULT 'agendado')"""
    )
    return con


def agendar(con, paciente, profissional, data, horario):
    # Evita dois agendamentos no mesmo horário com o mesmo profissional
    existe = con.execute(
        "SELECT 1 FROM agendamentos WHERE profissional=? AND data=? AND horario=? AND status='agendado'",
        (profissional, data, horario),
    ).fetchone()
    if existe:
        return None
    cur = con.execute(
        "INSERT INTO agendamentos (paciente, profissional, data, horario) VALUES (?,?,?,?)",
        (paciente, profissional, data, horario),
    )
    con.commit()
    return cur.lastrowid


def listar(con, data=None):
    q = "SELECT id, paciente, profissional, data, horario, status FROM agendamentos"
    args = ()
    if data:
        q += " WHERE data=?"
        args = (data,)
    return con.execute(q + " ORDER BY data, horario", args).fetchall()


def cancelar(con, agendamento_id):
    cur = con.execute("UPDATE agendamentos SET status='cancelado' WHERE id=?", (agendamento_id,))
    con.commit()
    return cur.rowcount > 0


if __name__ == "__main__":
    con = conectar()
    hoje = date.today().isoformat()
    print("Novo agendamento:", agendar(con, "Maria Exemplo", "Dra. Exemplo", hoje, "09:00"))
    print("Horário ocupado (deve ser None):", agendar(con, "João Exemplo", "Dra. Exemplo", hoje, "09:00"))
    for linha in listar(con, hoje):
        print(linha)
