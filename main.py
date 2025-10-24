import os
import io
import base64
import requests
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI
from PIL import Image

# ----------------------------
# 🔒 Load environment variables
# ----------------------------
load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

if not TELEGRAM_TOKEN or not OPENAI_API_KEY or not HUGGINGFACE_API_KEY:
    raise ValueError("⚠️ Missing one or more API keys in your .env file")

# ----------------------------
# 🔧 Initialize clients
# ----------------------------
openai_client = OpenAI(api_key=OPENAI_API_KEY)
HF_IMAGE_MODEL = "black-forest-labs/FLUX.1-schnell"

# ----------------------------
# /start command
# ----------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hi! I'm your AI bot.\n\n"
        "💬 Send me a message for text chat (OpenAI).\n"
        "🎨 /image_hf <prompt> → generate image with Hugging Face"
    )

# ----------------------------
# Text chat with OpenAI
# ----------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    try:
        response = openai_client.responses.create(
            model="gpt-4o-mini",
            input=user_message,
        )
        await update.message.reply_text(response.output_text)
    except Exception as e:
        await update.message.reply_text(f"⚠️ OpenAI Error: {e}")

# ----------------------------
# Image generation with OpenAI
# ----------------------------
async def generate_openai_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prompt = " ".join(context.args)
    if not prompt:
        await update.message.reply_text("Usage: /image_openai <prompt>")
        return

    await update.message.reply_text("🎨 Generating image with OpenAI... please wait ⏳")
    try:
        result = openai_client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024"
        )

        image_base64 = result.data[0].b64_json
        image_bytes = io.BytesIO(base64.b64decode(image_base64))

        filename = f"openai_{update.message.from_user.id}_{update.message.message_id}.png"
        with open(filename, "wb") as f:
            f.write(image_bytes.getbuffer())

        await update.message.reply_photo(photo=open(filename, "rb"), caption=f"🖼️ OpenAI: {prompt}")
        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"⚠️ Error generating OpenAI image: {e}")

# ----------------------------
# Image generation with Hugging Face
# ----------------------------
async def generate_hf_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prompt = " ".join(context.args)
    if not prompt:
        await update.message.reply_text("Usage: /image_hf <prompt>")
        return

    await update.message.reply_text("🎨 Generating image with Hugging Face... please wait ⏳")
    try:
        headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
        payload = {"inputs": prompt}

        response = requests.post(
            f"https://api-inference.huggingface.co/models/{HF_IMAGE_MODEL}",
            headers=headers,
            json=payload,
            timeout=60
        )

        if response.status_code != 200:
            await update.message.reply_text(f"⚠️ Hugging Face API Error: {response.text}")
            return

        filename = f"hf_{update.message.from_user.id}_{update.message.message_id}.png"
        with open(filename, "wb") as f:
            f.write(response.content)

        await update.message.reply_photo(photo=open(filename, "rb"), caption=f"🎨 Hugging Face: {prompt}")
        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"⚠️ Error generating Hugging Face image: {e}")

# ----------------------------
# Main bot function
# ----------------------------
def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("image_openai", generate_openai_image))
    app.add_handler(CommandHandler("image_hf", generate_hf_image))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("✅ Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
