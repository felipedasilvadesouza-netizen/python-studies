# Classificação final do Brasileirão de 2017: do 1º ao 20º lugar.
times_brasileirao = [
	'Corinthians', 'Palmeiras', 'Santos', 'Grêmio', 'Cruzeiro',
	'Flamengo', 'Vasco', 'Chapecoense', 'Atlético-MG', 'Botafogo',
	'Atlético-PR', 'Bahia', 'São Paulo', 'Fluminense', 'Sport',
	'Vitória', 'Coritiba', 'Avaí', 'Ponte Preta', 'Atlético-GO',
]
print(f"times do brasileirão:",times_brasileirao)
print(f"OS cincos primeiros são {times_brasileirao[0:5]}")
print(f"Os quatro ultimos são {times_brasileirao[16:20]}")
times_brasileirao_ordem = sorted(times_brasileirao)
print(f"OS times em ordem são {times_brasileirao_ordem}")
print(f"A chapeconce esta na {times_brasileirao.index('Chapecoense') + 1}°lugar")