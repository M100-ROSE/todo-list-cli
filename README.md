# Todo List CLI

A simple command-line interface to manage todo items. You can add, list, delete, and complete items from the terminal.

## Como usar

```bash
# Adicionar um item
python main.py add "Comprar leite"

# Listar itens
python main.py list-todos

# Concluir um item (ID fornecido)
python main.py complete 1

# Apagar um item (ID fornecido)
python main.py delete 1
```

Itens são salvos em `todos.json` no mesmo diretório do script.
