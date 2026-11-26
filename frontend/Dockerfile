# Берем официальный образ Node.js
FROM node:20-alpine

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем файлы package.json и package-lock.json
COPY package*.json ./

# Устанавливаем зависимости
RUN npm install

# Копируем весь остальной код фронтенда
COPY . .

# Открываем порт 3000
EXPOSE 3000

# Команда для запуска Nuxt (с флагом --host для Docker)
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]