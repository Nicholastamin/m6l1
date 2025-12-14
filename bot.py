import discord
import asyncio
from main import FusionBrainAPI
from config import TOKEN, api_key, secret_key

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

fb = FusionBrainAPI(
    "https://api-key.fusionbrain.ai/",
    api_key,
    secret_key
)

@client.event
async def on_ready():
    print(f"🤖 Bot aktif sebagai {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("$info"):
        await message.channel.send(
            "**🤖 AI Image Bot**\n\n"
                "Bot ini adalah **generator gambar berbasis AI** yang dapat membuat gambar "
                "dari deskripsi teks yang kamu tulis.\n\n"

                "**🛠️ Cara Kerja Singkat:**\n"
                "1️⃣ Kamu mengetik perintah `$img` diikuti deskripsi gambar\n"
                "2️⃣ Bot mengirim prompt ke AI\n"
                "3️⃣ AI memproses gambar (butuh beberapa detik)\n"
                "4️⃣ Bot mengirimkan hasil gambar ke chat\n\n"

                "**📌 Cara Menggunakan:**\n"
                "`$img <deskripsi gambar>`\n\n"

                "**✍️ Contoh Perintah:**\n"
                "`$img naga cyberpunk ultra detail`\n"
                "`$img kota futuristik malam hari`\n"
                "`$img matahari terbit di pegunungan`\n\n"

                "**📐 Spesifikasi Gambar:**\n"
                "• Resolusi: 1024 x 1024\n"
                "• Format: PNG\n"
                "• Jumlah: 1 gambar per perintah\n\n"

                "**⚠️ Catatan Penting:**\n"
                "• Proses gambar memerlukan waktu, harap bersabar\n"
                "• Jangan spam perintah berturut-turut\n"
                "• Gunakan deskripsi yang jelas untuk hasil terbaik\n\n"

                "**ℹ️ Perintah Lain:**\n"
                "`$info` → Menampilkan informasi bot\n\n"

                "🎨 Selamat berkreasi dan semoga hasil gambarnya keren!"
            )
        return










    if message.content.startswith("$img"):
        prompt = message.content.replace("$img", "").strip()

        if not prompt:
            await message.channel.send("⚠️ Contoh: `$img naga cyberpunk`")
            return

        await message.channel.send("🎨 Lagi gambar… AI lagi mikir keras 🧠")

      
        image_bytes = await asyncio.to_thread(
            fb.generate_image,
            prompt
        )

        with open("hasil.png", "wb") as f:
            f.write(image_bytes)

        await message.channel.send(
            file=discord.File("hasil.png"),
            content=f"🖼️ **Prompt:** {prompt}"
        )

client.run(TOKEN)
