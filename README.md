# Previsão do desempenho escolar
Autor: Higor Costa Valle Marquez Chagas 5174284
## Problema
Estimar a nota final (0 a 20) após a segunda etapa, usando idade, tempo de estudo, faltas e notas G1 e G2.
## Fonte
Student Performance, UCI, CC BY 4.0. Consulte dados/README.md.
## Reprodução
Crie um ambiente virtual e instale `python -m pip install -r requirements.txt`.
Execute os cinco notebooks em ordem numérica. O primeiro baixa a base oficial.
Teste: `python src/predict.py --age 17 --studytime 2 --absences 4 --G1 12 --G2 14`.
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
