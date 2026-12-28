"""Basic unit tests for the todo list CLI."""

import click
from click.testing import CliRunner

import main
from main import cli


def setup_function():
    """Reset state before each test."""
    main._todos = []


def test_add_command():
    runner = CliRunner()
    result = runner.invoke(cli, ['add', 'Buy milk'])
    assert result.exit_code == 0
    assert 'Added: Buy milk' in result.output


def test_list_todos_vazio():
    runner = CliRunner()
    result = runner.invoke(cli, ['list-todos'])
    assert result.exit_code == 0
    assert 'Current todos: none' in result.output


def test_add_list_complete_delete():
    runner = CliRunner()
    result = runner.invoke(cli, ['add', 'Task 1'])
    assert result.exit_code == 0
    result = runner.invoke(cli, ['add', 'Task 2'])
    assert result.exit_code == 0

    result = runner.invoke(cli, ['list-todos'])
    assert result.exit_code == 0
    assert 'Task 1' in result.output
    assert 'Task 2' in result.output

    # complete first item (id 1)
    result = runner.invoke(cli, ['complete', '1'])
    assert result.exit_code == 0
    assert 'Completed: 1' in result.output

    result = runner.invoke(cli, ['list-todos'])
    assert '[X] - Task 1' in result.output

    # delete first item (id 1)
    result = runner.invoke(cli, ['delete', '1'])
    assert result.exit_code == 0
    assert 'Deleted: 1' in result.output

    result = runner.invoke(cli, ['list-todos'])
    assert 'Task 1' not in result.output
    assert 'Task 2' in result.output


def test_complete_nao_encontrado():
    runner = CliRunner()
    result = runner.invoke(cli, ['complete', '99'])
    assert result.exit_code == 0
    assert 'Não encontrado: 99' in result.output


def test_delete_nao_encontrado():
    runner = CliRunner()
    result = runner.invoke(cli, ['delete', '99'])
    assert result.exit_code == 0
    assert 'Não encontrado: 99' in result.output


if __name__ == '__main__':
    cli()
