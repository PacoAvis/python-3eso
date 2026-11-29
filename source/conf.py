# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Python - 3º ESO'
# copyright = '2026, Paco Avis'
author = 'Paco Avis'

version = '1.0'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'es'


# Logotipo en la cabecera del menú lateral
html_logo = '_static/img/logo_web.png'

# Mostrar solamente el logotipo
html_theme_options = {
    'logo_only': True,
}

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

html_title = "Apuntes de Python - Lab. Robótica"

#html_css_files = ['css/custom.css',]


# Ocultar el enlace "Ver código fuente de la página"
html_show_sourcelink = False

# Ocultamos el copyright
html_show_copyright = False 
html_show_sphinx = False

# Archivo CSS para gestionar el aspecto de los contenidos
html_css_files = ['css/custom.css']

# Contenido para el pié de página 
html_context = {
    "footer_author": author,
    "footer_project": project,
    "footer_version": release,
}
