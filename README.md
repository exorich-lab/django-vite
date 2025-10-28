# Django Vite Starter 🚀

Современный Django стартер с интеграцией Vite, Tailwind CSS v4, HTMX и Alpine.js для быстрой и удобной веб-разработки.

## ✨ Особенности

- 🐍 **Django 5.2.7** - Последняя версия с улучшенной производительностью
- ⚡ **Vite** - Молниеносный сборщик с Hot Module Replacement
- 🎨 **Tailwind CSS v4** - Современный utility-first CSS фреймворк
- 🔄 **HTMX** - Динамический контент без JavaScript
- 🔥 **Alpine.js** - Легкая реактивность на фронтенде
- 🚀 **uv** - Ультра-быстрый менеджер пакетов Python
- 📁 **Модульная структура** - Чистая организация кода

## 🛠️ Требования

- **Python 3.11+**
- **Node.js 18+**
- **uv** (рекомендуется для установки)

## 🚀 Быстрый старт

### 1. Клонирование и установка

```bash
git clone <repository-url>
cd django-vite

# Установка Python зависимостей
uv sync

# Установка фронтенд зависимостей
cd frontend && npm install && cd ..
```

### 2. Инициализация базы данных

```bash
# Создание миграций
uv run python manage.py makemigrations

# Применение миграций
uv run python manage.py migrate

# Создание суперпользователя (опционально)
uv run python manage.py createsuperuser
```

### 3. Запуск серверов разработки

**Способ 1: Одновременный запуск (рекомендуется)**
```bash
uv run python manage.py devservers
```

**Способ 2: Отдельный запуск**
```bash
# Терминал 1: Django сервер
uv run python manage.py runserver

# Терминал 2: Vite dev server
cd frontend && npm run dev
```

### 4. Открытие приложения

Откройте [http://localhost:8000](http://localhost:8000) в вашем браузере.

## 📁 Структура проекта

```
django-vite/
├── config/                     # Django проект и настройки
│   ├── settings/              # Модульные настройки
│   │   ├── base.py           # Базовые настройки
│   │   ├── development.py    # Настройки разработки
│   │   └── production.py     # Настройки production
│   ├── urls.py              # Главные URL
│   └── wsgi.py              # WSGI конфигурация
├── core/                       # Основное приложение
│   ├── management/commands/   # Django management команды
│   ├── templates/           # Шаблоны приложения
│   ├── templatetags/        # Template tags
│   ├── views.py             # Views
│   ├── urls.py              # URL приложения
│   └── models.py           # Models
├── frontend/                   # Фронтенд исходники
│   ├── src/                 # Исходный код
│   │   ├── styles/          # CSS/SCSS файлы
│   │   ├── components/       # Alpine.js компоненты
│   │   └── main.js          # Точка входа
│   ├── dist/                # Сборка Vite
│   ├── package.json          # NPM зависимости
│   └── vite.config.js       # Конфигурация Vite
├── static/                     # Статические файлы Django
├── templates/                  # Глобальные шаблоны
├── media/                      # Медиа файлы
├── logs/                       # Логи приложения
├── .env                        # Переменные окружения
├── .gitignore                  # Git ignore правила
├── pyproject.toml              # Python зависимости
└── manage.py                   # Django management
```

## 🛠️ Разработка

### Django команды

```bash
# Управление базой данных
uv run python manage.py makemigrations
uv run python manage.py migrate
uv run python manage.py createsuperuser

# Работа со статикой
uv run python manage.py collectstatic

# Запуск серверов разработки
uv run python manage.py devservers --help  # Показать опции
uv run python manage.py devservers --django-port 8080 --vite-port 3000

# Django shell
uv run python manage.py shell
```

### Фронтенд команды

```bash
cd frontend

# Разработка
npm run dev                    # Vite dev server с HMR
npm run dev -- --host 0.0.0.0  # Доступ из сети

# Production сборка
npm run build                  # Сборка для production
npm run preview               # Предпросмотр сборки

# Анализ зависимостей
npm run analyze               # Анализ размера бандла
```

## 🎨 Tailwind CSS v4

Проект использует Tailwind CSS v4 с современными возможностями:

- **Utility-first подход** - Быстрая разработка UI
- **Just-in-Time компиляция** - Минимальный размер CSS
- **Современные возможности** - Container queries, CSS nesting
- **Кастомные утилиты** - Расширенные классы в `frontend/src/styles/input.css`

### Примеры использования

```html
<!-- Кастомные кнопки -->
<button class="btn btn-primary">Primary Button</button>
<button class="btn btn-secondary">Secondary Button</button>

<!-- Адаптивная сетка -->
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
  <!-- Контент -->
</div>

<!-- Анимации и переходы -->
<div class="hover:scale-105 transition-transform duration-200">
  Hover me
</div>
```

## 🔄 HTMX Интеграция

HTMX добавлен для динамического обновления контента:

```html
<!-- Простой AJAX запрос -->
<button
  hx-get="/api/data/"
  hx-target="#result"
  hx-swap="innerHTML">
  Загрузить данные
</button>

<div id="result">Контент появится здесь</div>
```

## 🔥 Alpine.js Компоненты

Alpine.js обеспечивает реактивность:

```html
<div x-data="{ count: 0 }">
  <button @click="count++">Счетчик: <span x-text="count"></span></button>
</div>
```

## 🔧 Конфигурация

### Environment Variables

Скопируйте `.env` и настройте:

```env
# Django
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Vite
VITE_DEV_SERVER=http://localhost:5173

# Production (опционально)
# DATABASE_URL=postgresql://user:pass@localhost/dbname
# EMAIL_HOST=smtp.gmail.com
# REDIS_URL=redis://localhost:6379/1
```

### Django Settings

- **base.py** - Общие настройки для всех окружений
- **development.py** - Настройки для разработки (DEBUG=True, HMR)
- **production.py** - Production настройки (безопасность, кэширование)

## 🚀 Production развертывание

### 1. Сборка фронтенда

```bash
cd frontend
npm run build
cd ..
```

### 2. Сборка статики Django

```bash
uv run python manage.py collectstatic --noinput
```

### 3. Настройка окружения

```bash
export DJANGO_SETTINGS_MODULE=config.settings.production
export SECRET_KEY=your-production-secret-key
export ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### 4. Запуск

```bash
uv run gunicorn config.wsgi:application
```

## 🧪 Тестирование

```bash
# Django тесты
uv run python manage.py test

# С покрытием
uv run python manage.py test --coverage

# Фронтенд тесты (если настроены)
cd frontend && npm test
```

## 📚 Дополнительные ресурсы

- [Django Documentation](https://docs.djangoproject.com/en/5.2/)
- [Vite Documentation](https://vitejs.dev/)
- [Tailwind CSS v4](https://tailwindcss.com/)
- [HTMX Documentation](https://htmx.org/)
- [Alpine.js Documentation](https://alpinejs.dev/)
- [UV Documentation](https://docs.astral.sh/uv/)

## 🤝 Вклад

1. Fork проект
2. Создайте feature ветку (`git checkout -b feature/amazing-feature`)
3. Commit изменения (`git commit -m 'Add amazing feature'`)
4. Push в ветку (`git push origin feature/amazing-feature`)
5. Откройте Pull Request

## 📄 Лицензия

MIT License - свободно для использования в коммерческих и личных проектах.

---

**Создано с ❤️ для современного Django развития**