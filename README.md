# SYSFIN

> Sistema Financeiro Inteligente para registrar, analisar, projetar e explicar gastos pessoais de forma clara, local e segura.

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-blue)
![Versao](https://img.shields.io/badge/versao-0.2.0-blue)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-aplicacao-FF4B4B?logo=streamlit&logoColor=white)
![Licenca](https://img.shields.io/badge/licenca-a%20definir-lightgrey)

## Sobre o projeto

O **SYSFIN** e um sistema financeiro pessoal em desenvolvimento, criado para ir alem de um controle simples de gastos. O objetivo e transformar transacoes financeiras em informacoes claras, previsoes e alertas que ajudem o usuario a entender seu comportamento e tomar decisoes antes do fechamento da fatura.

Exemplos de analises planejadas:

- Voce gastou 32% a mais com alimentacao neste mes.
- Sua media mensal com alimentacao e de R$ 520,00.
- Mantendo o ritmo atual, sua fatura podera fechar em R$ 4.800,00.
- Seu gasto com delivery aumentou por tres meses consecutivos.
- Voce ja utilizou 76% do limite do cartao.
- Existem despesas recorrentes ou possiveis cobrancas duplicadas.
- Parte da renda dos proximos meses ja esta comprometida com parcelamentos.

O projeto tambem tem finalidade educacional. Ele esta sendo desenvolvido passo a passo para praticar Python, Streamlit, bancos de dados, analise de dados, importacao de arquivos, testes e inteligencia artificial local.

## Problema que o SYSFIN pretende resolver

Aplicativos financeiros tradicionais frequentemente mostram apenas valores e graficos. O SYSFIN pretende responder quatro perguntas principais:

1. **O que aconteceu?**
2. **Por que aconteceu?**
3. **O que podera acontecer se o ritmo continuar?**
4. **O que pode ser feito para melhorar a situacao?**

O foco inicial e o controle de gastos no cartao de credito, incluindo limite utilizado, fatura atual, projecao de fechamento, metas, parcelamentos e comparacao entre periodos.

## Estado atual do desenvolvimento

A versao atual e um prototipo local. Ela inclui:

- Painel financeiro desenvolvido com Streamlit.
- Cadastro do nome do cartao.
- Informacao do limite total.
- Informacao do valor atual da fatura.
- Calculo do limite disponivel.
- Calculo do percentual utilizado.
- Barra de progresso do uso do limite.
- Alertas conforme o percentual utilizado.
- Calculo da media diaria de gastos.
- Projecao linear do fechamento da fatura.
- Comparacao da projecao com o limite do cartao.
- Validacao dos dias decorridos e do periodo total.
- Pagina separada para cadastro temporario de transacoes.
- Cadastro de data, descricao, categoria, tipo e valor.
- Validacao de descricao e valor.
- Exibicao das transacoes em tabela.
- Soma das despesas cadastradas.
- Exclusao de todas as transacoes temporarias.

> **Importante:** nesta etapa, as transacoes ficam no `st.session_state`. Elas ainda nao sao armazenadas permanentemente e podem desaparecer quando a sessao for encerrada. A persistencia em SQLite sera adicionada em uma etapa futura.

## Demonstracao das regras atuais

### Percentual utilizado do cartao

```text
percentual utilizado = fatura atual / limite total * 100
```

### Limite disponivel

```text
limite disponivel = limite total - fatura atual
```

### Projecao linear da fatura

```text
media diaria = fatura atual / dias decorridos
projecao = media diaria * dias totais do periodo
```

A projecao atual e uma estimativa linear. Versoes futuras deverao considerar historico, finais de semana, parcelas, despesas recorrentes e comportamento por categoria.

## Tecnologias utilizadas

- **Python:** linguagem principal.
- **Streamlit:** interface web local.
- **Git:** controle de versao.
- **GitHub:** hospedagem do codigo-fonte.
- **VS Code:** ambiente de desenvolvimento recomendado.

## Tecnologias planejadas

- **SQLite:** armazenamento local permanente.
- **Pandas:** tratamento e analise de dados.
- **OpenPyXL:** importacao e exportacao de planilhas Excel.
- **Plotly:** graficos interativos.
- **PyMuPDF ou pdfplumber:** extracao de texto de faturas em PDF.
- **Tesseract OCR:** leitura de documentos digitalizados.
- **Ollama:** execucao local de modelos de inteligencia artificial.
- **Pytest:** testes automatizados.

## Estrutura atual do projeto

```text
SYSFIN/
|-- app.py
|-- pages/
|   `-- 01_Transacoes.py
|-- requirements.txt
|-- .gitignore
`-- README.md
```

### Responsabilidade dos arquivos

- `app.py`: pagina principal e painel financeiro.
- `pages/01_Transacoes.py`: formulario e listagem temporaria de transacoes.
- `requirements.txt`: dependencias Python do projeto.
- `.gitignore`: arquivos que nao devem ser enviados ao GitHub.
- `README.md`: documentacao principal do projeto.

## Requisitos

Antes de executar o projeto, instale:

- Python 3.11 ou superior.
- Git.
- VS Code ou outro editor de sua preferencia.

## Instalacao no Windows

### 1. Clonar o repositorio

```powershell
git clone https://github.com/gittarcisioball/SYSFIN.git
```

### 2. Entrar na pasta do projeto

```powershell
cd SYSFIN
```

### 3. Criar o ambiente virtual

```powershell
python -m venv .venv
```

Se o comando `python` nao funcionar, tente:

```powershell
py -m venv .venv
```

### 4. Ativar o ambiente virtual

No PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Se a execucao de scripts estiver bloqueada, use temporariamente:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Depois, ative novamente:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependencias

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Executar a aplicacao

```powershell
python -m streamlit run app.py
```

A aplicacao normalmente ficara disponivel em:

```text
http://localhost:8501
```

## Como utilizar a versao atual

### Painel principal

1. Abra a pagina principal.
2. Informe o nome do cartao.
3. Informe o limite total.
4. Informe o valor atual da fatura.
5. Informe os dias decorridos.
6. Informe o total de dias do periodo.
7. Consulte o percentual utilizado, limite disponivel, media diaria e projecao.

### Pagina de transacoes

1. Abra `Transacoes` no menu lateral.
2. Escolha a data.
3. Informe uma descricao.
4. Escolha a categoria.
5. Escolha entre despesa e receita.
6. Informe um valor maior que zero.
7. Clique em `Cadastrar transacao`.
8. Consulte a tabela e o total de despesas.

## Categorias atuais

- Alimentacao
- Supermercado
- Delivery
- Transporte
- Combustivel
- Moradia
- Saude
- Educacao
- Lazer
- Assinaturas
- Compras
- Contas
- Taxas e juros
- Outros

## Roadmap

### Fase 1: fundamentos e prototipo

- [x] Criar o projeto e o ambiente virtual.
- [x] Criar a interface inicial com Streamlit.
- [x] Calcular limite disponivel e percentual utilizado.
- [x] Criar alertas por faixa de utilizacao.
- [x] Criar projecao linear da fatura.
- [x] Criar cadastro temporario de transacoes.
- [ ] Mostrar total de receitas.
- [ ] Calcular saldo entre receitas e despesas.
- [ ] Adicionar filtros por tipo e categoria.
- [ ] Excluir uma transacao especifica.

### Fase 2: banco de dados

- [ ] Criar banco SQLite.
- [ ] Criar tabela de transacoes.
- [ ] Criar tabela de categorias.
- [ ] Criar tabela de cartoes.
- [ ] Salvar transacoes permanentemente.
- [ ] Editar e excluir registros.
- [ ] Criar migracoes e backups locais.

### Fase 3: dashboard e analises

- [ ] Criar resumo mensal.
- [ ] Criar graficos por categoria.
- [ ] Comparar meses.
- [ ] Calcular media dos ultimos meses.
- [ ] Identificar variacoes percentuais.
- [ ] Detectar gastos fora do padrao.
- [ ] Explicar por que a fatura aumentou.
- [ ] Criar metas e limite diario sugerido.

### Fase 4: importacao de dados

- [ ] Importar CSV.
- [ ] Importar Excel.
- [ ] Criar tela de revisao antes da gravacao.
- [ ] Detectar possiveis duplicidades.
- [ ] Importar faturas em PDF.
- [ ] Adicionar OCR para PDFs digitalizados.

### Fase 5: inteligencia artificial local

- [ ] Integrar o Ollama.
- [ ] Criar resumo financeiro automatico.
- [ ] Explicar analises em linguagem simples.
- [ ] Sugerir categorias para descricoes desconhecidas.
- [ ] Criar chat financeiro com respostas verificaveis.
- [ ] Manter os calculos financeiros no Python.

## Principio de funcionamento da inteligencia

O SYSFIN seguira esta separacao:

```text
SQLite armazena os dados.
Python calcula os valores.
A inteligencia artificial explica os resultados.
```

A IA nao deve inventar valores nem substituir os calculos financeiros. Ela recebera resultados estruturados e os transformara em explicacoes claras.

## Privacidade e seguranca

O SYSFIN foi planejado para funcionar localmente. Dados financeiros reais nao devem ser enviados para este repositorio.

Nunca publique:

- Faturas reais.
- Planilhas financeiras pessoais.
- Bancos SQLite com dados reais.
- Arquivos `.env`.
- Senhas ou chaves de API.
- Numero completo do cartao.
- Codigo de seguranca do cartao.
- Credenciais bancarias.

O arquivo `.gitignore` deve bloquear esses formatos. Mesmo assim, sempre execute `git status` antes de cada commit.

## Limitacoes atuais

- Os dados ainda nao sao persistidos em banco.
- A projecao da fatura e linear.
- Ainda nao existem graficos.
- Ainda nao existe importacao de planilhas ou PDFs.
- A categorizacao ainda e manual.
- A inteligencia artificial local ainda nao foi integrada.
- O projeto ainda nao possui autenticacao para multiplos usuarios.

## Boas praticas para contribuir

1. Crie alteracoes pequenas e testaveis.
2. Verifique a aplicacao antes do commit.
3. Nao publique dados pessoais.
4. Escreva mensagens de commit claras.
5. Atualize este README quando houver mudancas importantes.
6. Adicione testes para regras financeiras criticas.

Exemplo de fluxo:

```powershell
git status
git add .
git status
git commit -m "Descreve a alteracao realizada"
git push
```

## Como contribuir

O projeto esta em fase inicial. Sugestoes, correcoes e melhorias podem ser enviadas por meio de issues ou pull requests.

Antes de contribuir:

1. Crie um fork do repositorio.
2. Crie uma branch para a alteracao.
3. Desenvolva e teste a funcionalidade.
4. Crie um commit claro.
5. Abra um pull request explicando a mudanca.

## Autor

Desenvolvido por **Tarcisio Vieira Alves**.

GitHub: [@gittarcisioball](https://github.com/gittarcisioball)

## Licenca

A licenca do projeto ainda sera definida.

Enquanto nao houver um arquivo `LICENSE`, o codigo permanece protegido pelos direitos autorais do autor e nao deve ser considerado automaticamente liberado para reutilizacao, modificacao ou distribuicao.

---

> **SYSFIN:** entenda para onde seu dinheiro esta indo antes que ele acabe.
