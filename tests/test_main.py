"""Basic unit tests for the todo list CLI."""

import click
from click.testing import CliRunner

from main import cli


def test_add_command():
    runner = CliRunner()
    result = runner.invoke(cli, ['add', 'Buy milk'])
    assert result.exit_code == 0
    assert 'Added: Buy milk' in result.output


if __name__ == '__main__':
    cli()
