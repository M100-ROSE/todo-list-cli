#!/usr/bin/env python3
"""Command-line interface for the todo list."""

import click


@click.group()
def cli():
    """Todo list CLI."""
    pass


@cli.command()
@click.argument('todo')
def add(todo):
    """Add a new todo item."""
    click.echo(f"Added: {todo}")


@cli.command()
def list_todos():
    """List all todo items."""
    click.echo("Current todos: none")


@cli.command()
@click.argument('item_id')
def delete(item_id):
    """Delete a todo item by its ID."""
    click.echo(f"Deleted: {item_id}")


@cli.command()
@click.argument('item_id')
def complete(item_id):
    """Mark a todo item as complete."""
    click.echo(f"Completed: {item_id}")