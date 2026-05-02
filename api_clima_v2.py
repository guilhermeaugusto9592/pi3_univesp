import requests
from collections import Counter

API_KEY = "107fa100a27668e81dedf75a292ed4e1"

cidade = input("Digite a cidade: ")
data_desejada = input("Digite a data (YYYY-MM-DD): ")

url = f"http://api.openweathermap.org/data/2.5/forecast?q={cidade}&appid={API_KEY}&units=metric&lang=pt_br"

response = requests.get(url)

if response.status_code == 200:
    dados = response.json()
    
    temperaturas_min = []
    temperaturas_max = []
    umidades = []
    condicoes = []

    for previsao in dados["list"]:
        data_previsao = previsao["dt_txt"].split(" ")[0]

        if data_previsao == data_desejada:
            temperaturas_min.append(previsao["main"]["temp_min"])
            temperaturas_max.append(previsao["main"]["temp_max"])
            umidades.append(previsao["main"]["humidity"])
            condicoes.append(previsao["weather"][0]["description"])

    if temperaturas_min:
        minima_dia = min(temperaturas_min)
        maxima_dia = max(temperaturas_max)
        umidade_media = sum(umidades) / len(umidades)

        # Condição predominante (moda)
        condicao_predominante = Counter(condicoes).most_common(1)[0][0]

        print(f"\nResumo do clima para {cidade} em {data_desejada}:")
        print(f"Temperatura mínima: {minima_dia:.1f}°C")
        print(f"Temperatura máxima: {maxima_dia:.1f}°C")
        print(f"Umidade média: {umidade_media:.1f}%")
        print(f"Condição predominante: {condicao_predominante}")

    else:
        print("\nData fora do intervalo de previsão (máx. 5 dias).")

else:
    print("Erro:", response.status_code)