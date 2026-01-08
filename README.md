# 📊 Análise Estatística de Salários em Dados

## 📌 Descrição do Projeto

Este projeto tem como objetivo realizar uma **análise estatística exploratória** de salários de profissionais da área de dados ao redor do mundo. A partir de um conjunto de dados contendo informações salariais, cargos, países, nível de experiência e características das empresas, foram aplicadas técnicas de **estatística descritiva**, **visualização de dados** e **análise de correlação** para identificar padrões e tendências relevantes no mercado de trabalho em dados.

O projeto foi desenvolvido com foco em **análise exploratória de dados (EDA)**, sendo aplicável a contextos de **RH, ciência de dados e análise econômica do trabalho**.

---

## 🎯 Objetivos da Análise

- Analisar a **distribuição salarial** de profissionais da área de dados  
- Identificar os **cargos mais frequentes**  
- Avaliar a influência do **nível de experiência**, **porte da empresa** e **região**  
- Comparar **salários médios entre países e cargos**  
- Investigar **relações estatísticas** entre salário, experiência e ano  
- Produzir visualizações para apoio à interpretação dos resultados  

---

## 🗂️ Estrutura do Dataset

O conjunto de dados possui **3.755 registros** e **10 variáveis**, incluindo:

- `salary_in_usd` — salário anual em dólares  
- `work_year` — ano de referência  
- `years_of_experience` — tempo de experiência profissional  
- `job_title` — cargo  
- `experience_level` — nível de experiência  
- `country` — país  
- `region` — região geográfica  
- `company_size` — porte da empresa  

A base de dados não apresenta valores ausentes, permitindo uma análise direta.

---

## 🧪 Metodologia

A análise foi estruturada nas seguintes etapas:

### 🔹 Etapa 01 — Exploração Inicial
- Inspeção da estrutura da base  
- Identificação de variáveis numéricas e categóricas  
- Verificação de valores ausentes  

### 🔹 Etapa 02 — Frequência e Distribuição das Categorias
- Cargos mais comuns  
- Distribuição do nível de experiência  
- Porte das empresas  
- Distribuição regional  

### 🔹 Etapa 03 — Estatística Descritiva dos Salários
- Média, mediana, desvio padrão, mínimo e máximo  
- Histograma da distribuição salarial  
- Boxplots por nível de experiência  

### 🔹 Etapa 04 — Comparações por País e Cargo
- Países com maiores médias salariais  
- Análise conjunta país × cargo  
- Identificação de cargos mais bem remunerados  

### 🔹 Etapa 05 — Correlações e Tendências
- Matriz de correlação entre salário, ano e experiência  
- Heatmap de correlação  
- Análise de tendências salariais ao longo do tempo  

---

## 📈 Principais Resultados

- Salário médio anual em torno de **US$ 137 mil**, com mediana próxima a **US$ 135 mil**  
- Distribuição salarial **assimétrica à direita**, com presença de salários elevados  
- Relação positiva moderada entre **salário e tempo de experiência**  
- Tendência positiva de crescimento salarial ao longo do tempo  
- Cargos especializados e de liderança apresentam as maiores médias salariais  
- Países com mercados tecnológicos mais maduros concentram os maiores salários  

---

## 🛠️ Tecnologias Utilizadas

- **Python**  
- **Pandas**  
- **Matplotlib**  
- **Seaborn**  

---

## ▶️ Como Executar o Projeto

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
