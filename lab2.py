import asyncio
from googletrans import Translator, LANGUAGES

import asyncio

async def CodeLang(lang: str) -> str:
    lang = lang.lower()

    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()

    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return f"Помилка: мова '{lang}' не знайдена!"

async def TransText(text):
    async with Translator() as translator:
        result = await translator.translate(text, dest = 'en')
    return result

async def LangDetect(text):
    async with Translator() as translator:
        inf = await translator.detect(text)
    return inf

text = "Я дуже люблю яблука"
print("Заданий текст: ", text)

print("\nПеревірка LangDetect:")
dr = asyncio.run(LangDetect(text))
print("Визначена мова: ", dr.lang)
print("Точність визначення: ",dr.confidence)

print("\nПеревірка TransText:")
tr = asyncio.run(TransText(text))
print(tr.text)

print("\nПеревірка CodeLang:")
cr1 = asyncio.run(CodeLang("en"))
cr2 = asyncio.run(CodeLang("french"))
print("Визначення назви мови за кодом: ", cr1)
print("Визначення коду мови за назвою: ", cr2)
