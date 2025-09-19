import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Atividade feita com Sara Sbardelotto, Eduardo de Oliveira e Monitor Guilherme Carvalho

def draw_plot():
    # prever como o nível do mar vai estar até 2050, com estatística e depois mostra um gráfico
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    # isso gera "pontinhos" no gráfico, que cresecem pois o mar sobe cada ano um pouco
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # linegress é uma função do SciPy usada para fazer regressão linear simples, onde está a média dos dados, para saber se aumentou ou diminuiu
    # slope, intercept, r_value, p_value, std_err = linregress(x, y)
    # slope (quanto o mar sobe a cada ano): coeficiente angular do linregress, indica quanto o y aumenta p/ cada unidade de x
    # intercept(pontpo de partida): coeficiente linear, onde a reta cruza o eixo y
    # r_value: coeficiente de correlação, mede força da relação linear, qunatos mais perto de 1, melhor
    # p_value: teste de hipotese para inclinação
    # std_err: erro padrão do coeficiente angular, mede a incerteza da estimativa da inclinação

    # Create first line of best fit, cria uma reta que "melhor" representa a subida
    
    # Calcula os melhores valores de slope e intercept para que a reta passe o mais próximo possível de todos os pontos
    # slope, intercept, r_value, p_value, std_err = linregress(x, y)
    slope, intercept, r_value, p_value, std_err = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    # Cria uma série de anos até 2050, pois o gráifco não quer apenas a previsão em 2025, ele quer uma linha contínua
    # range: sequência de números inteiros, posso passar dois parametros, onde começa e onde termina
    years_extended = pd.Series(range(1880, 2051))
    
    # Calcula os valores previstos
    # y (valor previsto, nível do mar) m(slope/inclinação) b(intercept, onde cruza y) x(variável indepedente, ano)
    # y = m * x + b
    sea_level_pred = intercept + slope * years_extended

    # Plota a linha
    plt.plot(years_extended, sea_level_pred, 'red', label="Best fit line (1880-2014)")

    # o primeiro considera todo o periodo, até 2014, após isso mostra o que acontecera se a média continuar
    # o segundo olha só os anos recentes, onde a subida do mar é mais rápida

    # Create second line of best fit
    # filtra os dados, criando um novo df só com os anos de 2000 até o último disponível
    df_recent = df[df["Year"] >= 2000]

    # Verifica a inclinação e o intercepto da reta que melhor se ajusta aos dados recentes, com x=anos recentes e y=nivel do mar recentes
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])

    # Cria anos de previsão a partir de range, assim, considerando valores do ano 2000 a 2051
    years_recent_extended = pd.Series(range(2000, 2051))

    # Calcula os valores previstos atravês de uma função
    sea_level_pred_recent = intercept_recent + slope_recent * years_recent_extended

    # plota a linha dos dados recentes previstos
    plt.plot(years_recent_extended, sea_level_pred_recent, 'orange', label="Best fit line (2000-2014)")

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
    
    # isso mostra que os valores podem variar dependendo dos dados utilizados