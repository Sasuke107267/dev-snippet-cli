# Dev Snippet CLI

A fast, zero-dependency Python command-line tool to store, search, and manage reusable code snippets locally.

## Features
- Save multi-word terminal commands and code snippets
- Retrieve snippets instantly by name
- Search across saved snippet names and code
- Delete outdated snippets cleanly

## Installation
Clone the repository and navigate into the project folder:

    git clone https://github.com/Sasuke107267/dev-snippet-cli.git


## Usage
- **Add a snippet:** `python app.py add git-undo "git reset --soft HEAD~1"`
- **Get a snippet:** `python app.py get git-undo`
- **Search snippets:** `python app.py search git`
- **Delete a snippet:** `python app.py delete git-undo`
- **List all snippets:** `python app.py list`

## License
Distributed under the MIT License. See `LICENSE` for more information.
