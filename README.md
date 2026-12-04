# Previsão do desempenho escolar
Autor: Higor Costa Valle Marquez Chagas 5174284
## Problema
Estimar a nota final (0 a 20) após a segunda etapa, usando idade, tempo de estudo, faltas e notas G1 e G2.
## Fonte
Student Performance, UCI, CC BY 4.0. Consulte dados/README.md.
## Reprodução
Recomenda-se Python 3.13.7 (64 bits no Windows). No teste com Python 3.14 no Windows, a instalação do pandas 2.2.3 falhou; utilize Python 3.13 para reproduzir o ambiente validado.

Baixe ou clone o repositório e abra o terminal na pasta principal do projeto.

### macOS e Linux (Bash/Zsh)
```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
for arquivo in notebooks/*.ipynb; do python -m nbconvert --to notebook --execute --inplace "$arquivo" || break; done
python src/predict.py --age 17 --studytime 2 --absences 4 --G1 12 --G2 14
```

### Windows (Prompt de Comando / CMD)
```cmd
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
for %f in (notebooks\*.ipynb) do .\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace "%f"
.\.venv\Scripts\python.exe src/predict.py --age 17 --studytime 2 --absences 4 --G1 12 --G2 14
```

Execute os cinco notebooks em ordem numérica e interrompa em caso de erro. O notebook 01 utiliza o CSV local e baixa a base oficial se o arquivo estiver ausente. O resultado esperado do teste é `Nota prevista: 14.19`.

### Ambientes testados
- macOS: cinco notebooks e previsões normal, mínima e máxima executados com sucesso.
- Windows: Python 3.13.7, instalação das dependências, cinco notebooks e previsões 14.19, 0.00 e 20.00 validados. O aviso de comunicação do Jupyter/ZeroMQ não impediu a execução.
- Linux: teste externo relatado com Python 3.13, cinco notebooks e previsão 14.19, antes do ajuste dos limites da previsão. O download direto da UCI não foi validado nesse ambiente.

## Resultados
- A base contém 649 registros e 33 colunas, sem valores ausentes ou duplicatas completas.
- A nota final média foi 11,91 de 20; a moda foi 11.
- As médias por categoria crescente de estudo foram 10,84; 12,09; 13,23 e 13,06. Isso indica associação, não causalidade.
- A correlação entre faltas e nota final foi -0,091, uma associação linear negativa fraca.
- A regressão linear foi selecionada pelo MAE médio na validação cruzada (0,819175 contra 0,819565 da Random Forest). No teste, obteve MAE de 0,748 e R² de 0,859. A Random Forest teve MAE de teste ligeiramente menor (0,716), mas a seleção foi feita exclusivamente pela validação no treino. A diferença de validação é muito pequena.
- A análise de outliers pelo método IQR identificou 79 ocorrências de valores extremos: 1 na idade, 21 nas faltas, 16 em G1, 25 em G2 e 16 em G3. Um estudante pode aparecer em mais de uma contagem. Os valores extremos válidos foram mantidos por representarem situações possíveis no contexto escolar, preservando os 649 registros.
## Limitações
Dados históricos de duas escolas portuguesas; não representam todos os estudantes. Previsão após G2, não no início do ano. Não utilizar para decisões individuais de alto impacto.
A regressão linear pode gerar valores fora da escala escolar. A função `prever()` limita a previsão ao intervalo de 0 a 20. As métricas apresentadas foram calculadas com as previsões originais, sem esse ajuste. O script recebe notas anteriores inteiras, conforme a base de dados.
## Trabalhos futuros
Validar em outras escolas e comparar modelos sem notas anteriores.
