# Руководство по использованию AI провайдеров

## Обзор

Приложение "Мониторинг конкурентов" теперь поддерживает два AI провайдера:
1. **ProxyAPI** - российский провайдер (платные модели OpenAI)
2. **OpenRouter** - международный провайдер (бесплатные модели)

## Настройка

### 1. ProxyAPI (Россия)

**Получение ключа:** https://proxyapi.ru/

**Документация:** https://proxyapi.ru/docs/openai-text-generation

**Доступные модели:**
- Текстовые: `gpt-4o`, `gpt-4o-mini`, `gpt-4-turbo`, `gpt-3.5-turbo`
- Vision: `gpt-4o`, `gpt-4o-mini`, `gpt-4-turbo`

**Настройка в .env:**
```env
PROXY_API_KEY=your_proxy_api_key_here
OPENAI_MODEL=gpt-4o-mini
OPENAI_VISION_MODEL=gpt-4o-mini
```

### 2. OpenRouter (Бесплатные модели)

**Получение ключа:** https://openrouter.ai/

**Документация:** https://openrouter.ai/docs

**Бесплатные текстовые модели:**
- `deepseek-r1:free` - DeepSeek R1
- `google/gemma-2-9b-it:free` - Google Gemma 2
- `meta-llama/llama-3-8b-instruct:free` - Meta Llama 3
- `mistralai/mistral-7b-instruct:free` - Mistral 7B
- `openchat/openchat-7b:free` - OpenChat 7B
- `nousresearch/nous-capybara-7b:free` - Nous Capybara 7B
- `sophosympatheia/midnight-rose-70b:free` - Midnight Rose 70B
- `qwen-2-7b-instruct:free` - Qwen 2

**Бесплатные Vision модели (для изображений):**
- `llama-3.2-90b-vision-instruct:free` - Llama 3.2 Vision
- `llava-1.5-7b-hf:free` - LLaVA 1.5
- `mistralai/pixtral-12b:free` - Pixtral 12B

**Настройка в .env:**
```env
OpenRo_API_KEY=your_openrouter_api_key_here
OpenRouter_MODEL=deepseek-r1:free
OpenRouter_VISION_MODEL=llama-3.2-90b-vision-instruct:free
```

## Выбор провайдера

### Через .env файл (по умолчанию)
```env
AI_PROVIDER=proxyapi  # или openrouter
```

### Через интерфейс приложения

В верхней части страницы есть блок "Настройки AI" с тремя выпадающими списками:

1. **Провайдер** - выбор между ProxyAPI и OpenRouter
2. **Модель (текст)** - выбор модели для анализа текста
3. **Модель (изображения)** - выбор модели для анализа изображений

Под селектами отображается статус подключения:
- 🟢 **Подключено** - API ключ настроен, можно использовать
- 🔴 **Не подключено (нет API ключа)** - нужно добавить ключ в .env

## Использование API

### Получение списка доступных моделей

```bash
GET http://localhost:8000/available_models
```

**Ответ:**
```json
{
  "providers": [
    {
      "id": "proxyapi",
      "name": "ProxyAPI (Россия)",
      "configured": true,
      "models": [
        {
          "id": "gpt-4o",
          "name": "GPT-4O",
          "type": "text",
          "provider": "proxyapi",
          "is_free": false
        }
      ]
    }
  ],
  "current_provider": "proxyapi",
  "current_text_model": "gpt-4o-mini",
  "current_vision_model": "gpt-4o-mini"
}
```

### Анализ текста с выбором модели

```bash
POST http://localhost:8000/analyze_text
Content-Type: application/json

{
  "text": "Текст для анализа...",
  "provider": "openrouter",
  "model": "deepseek-r1:free"
}
```

### Анализ изображения с выбором модели

```bash
POST http://localhost:8000/analyze_image?provider=openrouter&model=llama-3.2-90b-vision-instruct:free
Content-Type: multipart/form-data

[file]
```

### Парсинг сайта с выбором модели

```bash
POST http://localhost:8000/parse_demo
Content-Type: application/json

{
  "url": "https://example.com",
  "provider": "openrouter",
  "model": "llama-3.2-90b-vision-instruct:free"
}
```

## Рекомендации по выбору моделей

### Для быстрого анализа текста
- **ProxyAPI:** `gpt-4o-mini` (баланс цена/скорость)
- **OpenRouter:** `deepseek-r1:free` или `qwen-2-7b-instruct:free`

### Для качественного анализа
- **ProxyAPI:** `gpt-4o` (лучшее качество)
- **OpenRouter:** `sophosympatheia/midnight-rose-70b:free` (70B параметров)

### Для анализа изображений
- **ProxyAPI:** `gpt-4o-mini`
- **OpenRouter:** `llama-3.2-90b-vision-instruct:free` (90B параметров)

## Troubleshooting

### "Не подключено (нет API ключа)"

1. Проверьте, что API ключ добавлен в файл `.env`
2. Перезапустите сервер после изменения `.env`
3. Убедитесь, что ключ действителен

### Ошибки при анализе

1. Проверьте логи сервера (консоль, где запущен сервер)
2. Убедитесь, что выбранная модель поддерживает тип запроса (text/vision)
3. Проверьте баланс API ключа (если применимо)

## Примеры использования

### Пример 1: Анализ конкурента через OpenRouter (бесплатно)

1. В блоке "Настройки AI" выберите:
   - Провайдер: **OpenRouter (Бесплатно)**
   - Модель (текст): **deepseek-r1:free**
   
2. Перейдите в "Анализ текста"
3. Вставьте текст с сайта конкурента
4. Нажмите "Проанализировать"

### Пример 2: Анализ скриншота через ProxyAPI

1. В блоке "Настройки AI" выберите:
   - Провайдер: **ProxyAPI (Россия)**
   - Модель (изображения): **gpt-4o-mini**
   
2. Перейдите в "Анализ изображений"
3. Загрузите скриншот сайта конкурента
4. Нажмите "Проанализировать"

### Пример 3: Парсинг и анализ сайта

1. Выберите провайдера и модель для анализа изображений
2. Перейдите в "Парсинг сайта"
3. Введите URL (например: `example.com`)
4. Нажмите "Парсить и анализировать"

Сервер автоматически:
- Откроет сайт в браузере
- Сделает скриншот
- Извлечёт title, H1, текст
- Проведёт AI анализ через выбранную модель
