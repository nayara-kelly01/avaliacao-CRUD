# Biblioteca CRUD

## Descrição

Este projeto é um sistema CRUD simples para gerenciamento de uma biblioteca, desenvolvido com Flask e SQLite. Ele permite cadastrar, listar, editar e excluir **Livros** e **Autores**.

## Entidades

- **Autor**
  - `id`: Identificador único do autor.
  - `nome`: Nome do autor.
  - `nacionalidade`: Nacionalidade do autor.
  - `nascimento`: Data de nascimento do autor.

- **Livro**
  - `id`: Identificador único do livro.
  - `titulo`: Título do livro.
  - `ano`: Ano de publicação.
  - `genero`: Gênero do livro.
  - `autor_id`: Referência ao autor do livro.

## Relacionamento

- **Um Livro pertence a um Autor**.
- Um autor pode ter vários livros cadastrados.
- O relacionamento é implementado via chave estrangeira (`autor_id`) na tabela de livros.

## Como executar o projeto

1. **Clone o repositório ou copie os arquivos para uma pasta local.**

2. **Instale as dependências:**
   ```
   pip install -r requirements.txt
   ```

3. **Execute o aplicativo:**
   ```
   python app.py
   ```

4. **Acesse no navegador:**
   ```
   http://localhost:5000
   ```

Pronto! Agora você pode gerenciar autores e livros pela interface web.