# Tutoria Digital Escolar — PIE II / ADS
Projeto demonstrativo de acompanhamento pedagógico. Implementação nova, não é uma exportação do sistema anteriormente publicado.

## Executar
Requer Python 3.10+.
```bash
python -m venv .venv
```
Windows: `.venv\Scripts\activate` (ou execute `iniciar.bat`). Linux/macOS: `source .venv/bin/activate`.
```bash
python -m pip install -r requirements.txt
python app.py
```
Abra http://127.0.0.1:5000. O SQLite é criado automaticamente usando `database/schema.sql`.

Demonstração local: `demo@exemplo.com` / `TutoriaDemo2026!`.

## Funcionalidades
Login/logout, cadastro, edição e exclusão de alunos, registro e histórico de tutorias, indicadores. A exclusão do aluno também exclui seus registros.

## Pendências
Edição de tutorias, exportação PDF, perfis de acesso, testes ampliados, backups e implantação segura. Use somente dados fictícios. Não publique o banco, dados de alunos ou credenciais reais. Para produção, é necessário desabilitar a conta de demonstração, implementar gerenciamento de usuários, HTTPS e configurar armazenamento persistente e servidor WSGI. `.env.example` documenta variáveis opcionais, que devem ser definidas no ambiente do processo; não é carregado automaticamente. O GitHub hospeda o código, não executa Flask via GitHub Pages.

## Publicar
Crie um repositório público vazio no GitHub e execute na pasta do projeto:
```bash
git init
git add .
git commit -m "Projeto PIE II - Tutoria Digital"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/tutoria-digital-pie2.git
git push -u origin main
```
