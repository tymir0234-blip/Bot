import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# КОНФИГУРАЦИЯ
# ⚠️ ВНИМАНИЕ: Этот токен теперь публичный! Замените его немедленно!
TOKEN = '7824185669:AAGxDd76V30dIG5mFcMB59PsZA6BVcLWXHQ'

# Замените эти значения на реальные
YOUR_USERNAME = '@Nftbigsigmaboy'  # Ваш username в Telegram
YOUR_USER_ID = 8591295851  # Замените на ваш реальный ID (цифровой)
GROUP_CHAT_ID = 1003674104029  # Замените на ID вашей группы/канала

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    await update.message.reply_text(
        '👋 Отправьте ваш пост для рассмотрения'
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка сообщений от пользователей"""
    try:
        # Проверяем, задан ли YOUR_USER_ID
        if YOUR_USER_ID and YOUR_USER_ID != 0:
            try:
                # Пытаемся переслать сообщение вам
                await context.bot.forward_message(
                    chat_id=YOUR_USER_ID,
                    from_chat_id=update.message.chat_id,
                    message_id=update.message.message_id
                )
                logger.info(f"Сообщение переслано пользователю {YOUR_USER_ID}")
            except Exception as e:
                logger.warning(f"Не удалось переслать пользователю: {e}")
        
        # Проверяем, задан ли GROUP_CHAT_ID
        if GROUP_CHAT_ID and GROUP_CHAT_ID != 0:
            try:
                # Пытаемся переслать сообщение в группу
                await context.bot.forward_message(
                    chat_id=GROUP_CHAT_ID,
                    from_chat_id=update.message.chat_id,
                    message_id=update.message.message_id
                )
                logger.info(f"Сообщение переслано в группу {GROUP_CHAT_ID}")
            except Exception as e:
                logger.warning(f"Не удалось переслать в группу: {e}")
        
        # Уведомляем отправителя об успешной отправке
        await update.message.reply_text("✅ Ваш пост будет рассмотрен")
        
        logger.info(f"Получен пост от пользователя {update.message.from_user.id}")
        
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
        await update.message.reply_text("❌ Ошибка отправки поста")

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик ошибок"""
    logger.error(f"Ошибка обработчика: {context.error}")
    if update and update.message:
        try:
            await update.message.reply_text("❌ Ошибка отправки поста")
        except:
            pass

def main():
    """Запуск бота"""
    # Предупреждение о публичном токене
    print("⚠️ ВНИМАНИЕ: Используется публичный токен бота!")
    print("⚠️ ЗАМЕНИТЕ ТОКЕН НЕМЕДЛЕННО через @BotFather!")
    print("=" * 50)
    
    # Создаем Application
    application = Application.builder().token(TOKEN).build()
    
    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", start))
    
    # Регистрируем обработчик всех типов сообщений
    application.add_handler(MessageHandler(
        filters.TEXT | filters.PHOTO | filters.VIDEO | 
        filters.DOCUMENT | filters.AUDIO | filters.VOICE |
        filters.VIDEO_NOTE | filters.STICKER | filters.ANIMATION,
        handle_message
    ))
    
    # Регистрируем обработчик ошибок
    application.add_error_handler(error_handler)
    
    # Запускаем бота
    print("Бот запускается...")
    print(f"Имя бота: @{application.bot.username}")
    print(f"ID бота: {application.bot.id}")
    
    if YOUR_USER_ID == 0:
        print("⚠️ YOUR_USER_ID не установлен! Сообщения не будут приходить вам!")
    if GROUP_CHAT_ID == 0:
        print("⚠️ GROUP_CHAT_ID не установлен! Сообщения не будут пересылаться в группу!")
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()