name = input("Имя клиента: ?")
business = input("Тип бизнес: ")
question = input("Какой вопрос у клиента ?")
def generate_answer(business):
    if business.lower() == "автосервис":
        return "Рекомендую усилить отзывы, рекламу в Яндекс Картах и SEO."
    elif business.lower() ==  "кафе":
        return "Запустить программу лояльности и рекламу в социальных сетях."
    elif business.lower() == "магазин":
        return "Создать интернет-магазин и подключить Telegram. "
    else:
        return "Необходимо провести анализ бизнес."
answer = generate_answer(business)
print()
print("------ ОТЧЕТ ------")
print("Клиентов:", name)
print("Бизнес:", business)
print("Запрос:", question)
print("")
print("Ответ AI")
print(answer)
with open("clients.txt", "a", encoding="utf-8") as file:
    file.write(f"Клиент: {name}\n")
    file.write(f"Бизнес: {business}\n")
    file.write(f"Запрос: {question}\n")
    file.write(f"Ответ: {answer}\n")
    file.write("------------------\n")
