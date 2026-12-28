#!/usr/bin/env python3
"""Command-line interface for the todo list."""

import click
import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")


def _load_todos():
    if os.path.isfile(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def _save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


_todos = _load_todos()


@click.group()
def cli():
    """Todo list CLI."""
    pass


@cli.command()
@click.argument("todo")
def add(todo):
    """Add a new todo item."""
    novo_id = max([t["id"] for t in _todos], default=0) + 1
    _todos.append({"id": novo_id, "texto": todo, "feito": False})
    _save_todos(_todos)
    click.echo(f"Added: {todo}")


@cli.command()
def list_todos():
    """List all todo items."""
    if not _todos:
        click.echo("Current todos: none")
        return
    for t in _todos:
        status = " [X]" if t["feito"] else " [ ]"
        click.echo(f"{t['id']}{status} - {t['texto']}")


@cli.command()
@click.argument("item_id", type=int)
def delete(item_id):
    """Delete a todo item by its ID."""
    global _todos
    antes = len(_todos)
    _todos = [t for t in _todos if t["id"] != item_id]
    if len(_todos) == antes:
        click.echo(f"Não encontrado: {item_id}")
        return
    _save_todos(_todos)
    click.echo(f"Deleted: {item_id}")


@cli.command()
@click.argument("item_id", type=int)
def complete(item_id):
    """Mark a todo item as complete."""
    for t in _todos:
        if t["id"] == item_id:
            t["feito"] = True
            _save_todos(_todos)
            click.echo(f"Completed: {item_id}")
            return
    click.echo(f"Não encontrado: {item_id}")


if __name__ == "__main__":
    cli()