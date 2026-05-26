# Aplicações Desktop - Python

![Status](https://img.shields.io/badge/status-em%20andamento-blue)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-green)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-FFD43B?logo=python&logoColor=black)
![PyQt6](https://img.shields.io/badge/PyQt6-41CD52?logo=qt&logoColor=white)

Repositório oficial com o material didático da disciplina **Aplicações Desktop**, ministrada no **Senac-MG**, nos cursos técnico e de graduação. A disciplina aborda o desenvolvimento de interfaces gráficas com Python, contemplando desde os fundamentos da biblioteca padrão até soluções profissionais para aplicações desktop.

---

## Sobre o repositório

Este repositório centraliza os exemplos práticos trabalhados ao longo das aulas. Cada diretório corresponde a um conteúdo específico da disciplina, contendo o código completo e funcional desenvolvido em sala. O material foi estruturado para servir tanto como referência durante o curso quanto como base de consulta posterior.

---

## Bibliotecas utilizadas

| Biblioteca | Descrição |
|------------|-----------|
| [Tkinter](https://docs.python.org/3/library/tkinter.html) | Biblioteca nativa do Python para construção de interfaces gráficas |
| [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) | Extensão moderna e estilizada baseada no Tkinter |
| [PyQt6](https://pypi.org/project/PyQt6/) | Biblioteca profissional para interfaces gráficas avançadas, baseada no framework Qt |

---

## Estrutura do repositório

Cada diretório agrupa um conteúdo específico da disciplina, com os códigos desenvolvidos em sala e materiais complementares.

```
python-desktop/
├── README.md
├── janela_basica/         # Janela principal, Entry, Button e Label
├── layouts/               # Gerenciadores de layout: pack, grid e place
├── eventos/               # Eventos de mouse e teclado com .bind()
└── atividades/
    └── gabaritos/         # Correções das atividades propostas
```

---

## Requisitos

### Versão do Python

Recomenda-se a utilização do **Python 3.10 ou superior**.

### Instalação das dependências

As bibliotecas externas podem ser instaladas via `pip`:

```bash
pip install customtkinter PyQt6
```

O **Tkinter** já acompanha a instalação padrão do Python e não requer instalação adicional.

---

## Como executar os exemplos

Para executar qualquer um dos códigos localmente:

```bash
# Clone o repositório
git clone https://github.com/mariannarossim/python-desktop.git

# Acesse o diretório do conteúdo desejado
cd python-desktop/janela_basica

# Execute o arquivo Python
python nome_do_arquivo.py
```

Recomenda-se o uso de um ambiente virtual (`venv`) para isolar as dependências do projeto:

```bash
python -m venv venv
# Ativação no Windows
venv\Scripts\activate
# Ativação no Linux/macOS
source venv/bin/activate
```

---

## Objetivos de aprendizagem

Ao final da disciplina, espera-se que o aluno seja capaz de:

- Compreender os fundamentos do desenvolvimento de aplicações desktop com Python
- Construir interfaces gráficas utilizando os principais componentes (widgets)
- Aplicar os diferentes gerenciadores de layout para organizar elementos na tela
- Implementar interatividade por meio de eventos de mouse e teclado
- Diferenciar e selecionar a biblioteca adequada conforme a complexidade do projeto
- Aplicar boas práticas de organização e estruturação de código

---

## Sobre o material

Todo o código deste repositório é de autoria própria, desenvolvido para fins didáticos com o objetivo de apoiar o ensino em sala de aula. O conteúdo pode ser utilizado, adaptado e compartilhado, desde que mantidos os devidos créditos.

---

## Autora

**Marianna Rossi**

[GitHub](https://github.com/mariannarossim)

---

## Licença

Este material está licenciado sob a [MIT License](https://opensource.org/licenses/MIT) e pode ser utilizado para fins de estudo e ensino, mantendo os créditos da autora.
