import telebot
import os
from yt_dlp import YoutubeDL

# --- APNA TOKEN YAHAN DALEIN ---
BOT_TOKEN = "8245125335:AAHqvPcya_1smQYynAlRr6rGXIhRLJww1qs"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🚀 **SHV Media Downloader**\n\nBas Instagram ya YouTube ka link bhejo, main video download kar dunga!")

@bot.message_handler(func=lambda message: True)
def download_media(message):
    url = message.text
    
    # Check if it's a link
    if "youtube.com" in url or "youtu.be" in url or "instagram.com" in url:
        msg = bot.reply_to(message, "⏳ Processing... Video download ho rahi hai.")
        
        # File name setting
        file_name = f"{message.chat.id}_video.mp4"
        
        ydl_opts = {
            'format': 'best[ext=mp4]/best',
            'outtmpl': file_name,
            'max_filesize': 50000000, # 50MB limit for Telegram
            'quiet': True
        }
        
        try:
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            # Sending the video
            with open(file_name, 'rb') as video:
                bot.send_video(message.chat.id, video, caption="✅ Powered by SHV AI")
            
            # Delete file after sending to save phone storage
            os.remove(file_name)
            bot.delete_message(message.chat.id, msg.message_id)
            
        except Exception as e:
            bot.edit_message_text("❌ Error: Video bahut badi hai ya link private hai.", message.chat.id, msg.message_id)
            if os.path.exists(file_name):
                os.remove(file_name)
    else:
        bot.reply_to(message, "⚠️ Please valid YouTube ya Instagram link bhejein.")

print("🚀 Downloader Bot is Online!")
bot.infinity_polling()
