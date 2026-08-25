import telebot
import yt_dlp
import os
import time

# ضع التوكن الخاص بك هنا
TOKEN = '8334922005:AAGo1Rw4z_e_HhDi1bdC2bAsmwR18DxsF_w'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "أهلاً بك! 🎬\n"
        "لتحميل جزء مخصص، أرسل رسالة بالشكل التالي:\n\n"
        "الرابط وقت_البداية وقت_النهاية\n\n"
        "مثال:\n"
        "https://youtu.be/EXAMPLE 00:01:00 00:01:30"
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        parts = message.text.split()
        if len(parts) != 3:
            bot.reply_to(message, "⚠️ التنسيق خاطئ. يرجى إرسال: الرابط البداية النهاية")
            return

        url, start_time, end_time = parts
        chat_id = message.chat.id
        output_file = f"{chat_id}_clip.mp4"

        bot.reply_to(message, "⏳ جاري المعالجة والقص...")

        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4',
            'outtmpl': output_file,
            'external_downloader': 'ffmpeg',
            'external_downloader_args': {
                'ffmpeg_i': ['-ss', start_time, '-to', end_time]
            }
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        with open(output_file, 'rb') as video:
            bot.send_video(chat_id, video)

        os.remove(output_file)

    except Exception as e:
        bot.reply_to(message, f"❌ حدث خطأ أثناء التحميل: {e}")

# infinity_polling تضمن استمرار تشغيل البوت وإعادة الاتصال تلقائياً عند انقطاع الشبكة
print("البوت يعمل الآن ومستمر في الخدمة...")
bot.infinity_polling(timeout=20, long_polling_timeout=5)
