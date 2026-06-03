# Quiz — Międzynarodowe łańcuchy dostaw

Aplikacja webowa z quizem (w 100% po polsku), przygotowana na podstawie materiału z wykładu:
*Międzynarodowe łańcuchy dostaw* (UEK Kraków).

## Jak uruchomić

Wszystko jest w katalogu `web/`.

```bash
cd web
npm install
npm run dev
```

## Jak zbudować (build)

```bash
cd web
npm run build
npm run preview
```

## Baza pytań

- Plik z pytaniami: `web/src/quiz/questions.ts` (132 pytania)
- Kategorie: przedsiębiorstwo i otoczenie, wprowadzenie do ZŁD, logistyka, łańcuch dostaw, integracja, partnerstwo, sektor TSL, 1PL–5PL, dystrybucja, kanały dystrybucyjne, strategie dystrybucji, obsługa klienta, CRM
- Każde pytanie ma:
  - odpowiedzi wielokrotnego wyboru,
  - wskazaną poprawną odpowiedź,
  - **wyjaśnienie** oraz **uzasadnienia dla każdej opcji**.

## Regeneracja pytań

```bash
python scripts/generate-questions.py
```

## Funkcje

- Wybór liczby pytań i kategorii
- Losowanie pytań przy każdym starcie
- Tasowanie odpowiedzi z równomiernym rozkładem poprawnej litery (A/B/C/D)
- Podsumowanie z listą pomyłek na końcu
