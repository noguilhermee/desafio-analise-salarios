# Desafio: Análise Estatística de Salários em Dados
@author: Guilherme Nogueira
## IMPORTAÇÕES
# Gerais
import numpy as np
import pandas as pd

# Gráficos
import seaborn as sns
import matplotlib.pyplot as plt
## Etapa 01) Importação e Exploração Inicial da Base
# Importando o dataset

df = pd.read_csv("../data/salario_profissionais_dados.csv")
# Visualização inicial dos dados

df.head(10)
# Dimensão da base de dados

df.shape
# Informações gerais e tipos das variáveis

df.info()
# Verificação de valores ausentes

print(f"Quantidade de valores nulos: ")

df.isnull().sum()
# Estatísticas descritivas iniciais (numéricas)

df.describe()
## Etapa 02) Frequência e Distribuição das Categorias
### Cargos mais frequentes (job_title)

- O cargo de Data Engineer é o mais recorrente, representando aproximadamente 27,7% da amostra, seguido por Data Scientist (22,4%) e Data Analyst (16,3%). Em conjunto, esses três cargos correspondem a mais de dois terços dos registros, evidenciando que a base reflete majoritariamente profissionais envolvidos diretamente na construção, análise e modelagem de dados. Cargos mais especializados ou gerenciais, como Machine Learning Engineer, Analytics Engineer e Data Science Manager, aparecem com menor frequência, indicando uma menor representatividade de funções altamente especializadas ou de liderança no conjunto analisado.
# Frequência absoluta (Top 10)
df["job_title"].value_counts().head(10)
# Frequência relativa (%)

df["job_title"].value_counts(normalize=True).head(10)*100
### Nível de experiência (experience_level)

- A distribuição do nível de experiência evidencia uma forte predominância de profissionais sêniores na base de dados, que representam cerca de 67,0% do total de registros. Os profissionais de nível intermediário correspondem a aproximadamente 21,4%, enquanto os iniciantes somam 8,5% da amostra. Já os cargos de nível executivo aparecem de forma residual, com pouco mais de 3,0% dos registros. Essa configuração indica que o conjunto de dados é majoritariamente composto por profissionais com maior senioridade, o que tende a elevar os salários médios observados e deve ser considerado na interpretação das análises salariais subsequentes.
# Frequência absoluta

df["experience_level"].value_counts()
# Frequência relativa (%)

df["experience_level"].value_counts(normalize=True) * 100
### Tamanho da empresa (company_size)

- A análise do porte das empresas revela que a amostra é amplamente dominada por organizações de médio porte, que concentram cerca de 84,0% dos registros. Empresas de grande porte representam aproximadamente 12,1% da base, enquanto empresas de pequeno porte correspondem a apenas 3,9% dos profissionais analisados. Essa forte concentração em empresas médias sugere que os resultados salariais refletem majoritariamente a realidade desse tipo de organização, devendo-se ter cautela ao generalizar as conclusões para contextos de startups ou grandes corporações multinacionais.
# Frequência absoluta

df["company_size"].value_counts()
# Frequência relativa (%)

df["company_size"].value_counts(normalize=True) * 100
### Distribuição por região (region)

- A distribuição regional dos profissionais evidencia uma forte concentração da amostra nas Américas, que representam aproximadamente 83,6% dos registros. A Europa aparece em segundo lugar, com cerca de 12,4%, enquanto as regiões da Ásia, África e Oceania apresentam participação bastante reduzida, somando conjuntamente menos de 4% da base. Essa assimetria regional indica que os resultados obtidos refletem predominantemente o mercado de trabalho das Américas, o que pode influenciar significativamente os níveis salariais observados e limita a generalização dos achados para outras regiões globais.
df["region"].value_counts().head(10)
df["region"].value_counts(normalize=True).head(10) * 100
## Etapa 03) Estatísticas Descritivas
### Medidas de tendência central

- A análise das medidas de tendência central indica que o salário médio anual dos profissionais da base é de aproximadamente US$ 137,6 mil, enquanto a mediana é de US$ 135 mil. A proximidade entre média e mediana sugere uma distribuição salarial relativamente equilibrada, com influência moderada de salários mais elevados, indicando que valores extremos não distorcem de forma significativa o comportamento central da remuneração observada.
media_salario = df["salary_in_usd"].mean()
mediana_salario = df["salary_in_usd"].median()

print(f"Média do Salário: ${media_salario:.2f} | Mediana: ${mediana_salario:.2f}")
### Medidas de dispersão

- As medidas de dispersão evidenciam uma elevada heterogeneidade salarial na base analisada. O desvio padrão de aproximadamente US$ 63,1 mil indica ampla variação em torno do salário médio, refletindo diferenças significativas entre perfis profissionais, níveis de experiência e contextos regionais. Além disso, a amplitude salarial é expressiva, com valores mínimos em torno de US$ 5,1 mil e máximos que chegam a US$ 450 mil anuais, o que confirma a presença de extremos salariais e reforça a necessidade de análises segmentadas para uma compreensão mais precisa da estrutura de remuneração no setor de dados.
desvio_padrao = df["salary_in_usd"].std()
salario_min = df["salary_in_usd"].min()
salario_max = df["salary_in_usd"].max()

desvio_padrao, salario_min, salario_max
# Estatística descritiva completa

df["salary_in_usd"].describe()

### Distribuição geral dos salários (histograma)

- A distribuição dos salários apresenta uma assimetria positiva (à direita), com maior concentração de profissionais em faixas salariais intermediárias, aproximadamente entre US$ 80 mil e US$ 180 mil anuais. Observa-se uma cauda longa à direita, indicando a presença de salários elevados, menos frequentes, que se estendem até valores próximos de US$ 450 mil. Esse padrão confirma a heterogeneidade do mercado de trabalho em dados e explica a dispersão observada nas medidas estatísticas, refletindo diferenças de senioridade, cargos e contextos regionais.
plt.hist(df["salary_in_usd"], bins=30)
plt.title("Distribuição dos salários (USD)")
plt.xlabel("Salário anual em USD")
plt.ylabel("Frequência")
plt.show()
### Comparação salarial por nível de experiência

- A comparação das médias salariais por nível de experiência evidencia uma progressão clara da remuneração ao longo da carreira. Profissionais em nível inicial (EN) apresentam salário médio de aproximadamente US$ 78,5 mil anuais, enquanto os de nível intermediário (MI) recebem, em média, cerca de US$ 104,5 mil. Já os profissionais sêniores (SE) alcançam uma média salarial em torno de US$ 153,1 mil, e os executivos (EX) apresentam os maiores valores, com média próxima de US$ 194,9 mil. Esse padrão confirma a forte relação positiva entre experiência e remuneração no mercado de trabalho em dados, reforçando a importância da senioridade como determinante salarial.
- O boxplot da distribuição salarial por nível de experiência evidencia diferenças claras e sistemáticas entre os grupos. Observa-se um aumento progressivo das medianas salariais à medida que o nível de experiência avança de iniciante (EN) para intermediário (MI), sênior (SE) e executivo (EX). Além disso, os níveis mais elevados de experiência apresentam maior dispersão salarial e maior número de outliers, indicando uma heterogeneidade mais acentuada de remuneração nesses grupos, possivelmente associada à diversidade de cargos, responsabilidades e mercados de atuação.
df.groupby("experience_level")["salary_in_usd"].mean()
# Boxplot: salário × nível de experiência

plt.figure()
df.boxplot(column="salary_in_usd", by="experience_level")
plt.title("Distribuição salarial por nível de experiência")
plt.suptitle("")
plt.xlabel("Nível de experiência")
plt.ylabel("Salário anual em USD")
plt.show()
## Etapa 04)  Comparações por País

- Israel apresenta a maior média salarial, seguido por Malásia e Porto Rico, enquanto Estados Unidos e Canadá também figuram entre os países com remunerações mais elevadas para profissionais de dados.
- Observa-se também, que as maiores médias salariais concentram-se em cargos altamente especializados ou de liderança, como AI Scientist, Data Analytics Lead e Director of Data Science, sobretudo em países com mercados tecnológicos mais maduros. Esses resultados reforçam que, embora medidas agregadas sejam úteis para caracterizar o comportamento geral dos salários, análises estratificadas por função e localização são essenciais para captar a heterogeneidade e os extremos salariais presentes no setor.
# Média salarial por país

salario_pais = (
    df.groupby("country")["salary_in_usd"]
    .mean()
    .sort_values(ascending=False)
)
# Top 10 países com maiores médias salariais

# salario_pais.head(10)
salario_pais.head(10).round(2)
# Média salarial por país e cargo

salario_pais_cargo = (
    df.groupby(["country", "job_title"])["salary_in_usd"]
    .mean()
    .sort_values(ascending=False)
)

salario_pais_cargo.head(15)
## Etapa 05) Correlações e Tendências
Existe alguma tendência de aumento salarial com os anos?

- Sim, existe uma tendência positiva, porém moderada. A correlação entre o salário anual e o ano de referência é de aproximadamente 0,23, indicando que, ao longo do tempo, os salários tendem a crescer, mas esse aumento não é forte nem linear. Esse resultado sugere que fatores temporais — como maturidade do mercado, inflação e maior demanda por profissionais de dados — contribuem para o crescimento salarial, embora não sejam os principais determinantes da remuneração.
Quanto maior o tempo de experiência, maior o salário?
- Sim. A correlação entre salário e tempo de experiência é positiva e mais expressiva, com coeficiente em torno de 0,41, o que caracteriza uma relação moderada. Isso indica que profissionais com mais anos de experiência tendem, em média, a receber salários mais elevados. Esse achado reforça a experiência profissional como um dos principais fatores associados à remuneração no mercado de trabalho em dados, ainda que outros elementos — como cargo, país e porte da empresa — também exerçam influência relevante.

### Matriz de correlação
corr_matrix = df[["salary_in_usd", "work_year", "years_of_experience"]].corr()

print(corr_matrix)
plt.figure(figsize=(6, 4))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)

plt.title("Matriz de Correlação entre Salário, Ano e Experiência")
plt.show()
