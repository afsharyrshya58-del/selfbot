from telethon import TelegramClient, events
from telethon.tl import functions
import asyncio
from datetime import datetime

api_id = 27465339
api_hash = "be09166ecf48b38763fb58c06f2c2fe5"

client = TelegramClient("clock", api_id, api_hash)

time_enabled = True

font_mode = 1
banner_enabled = False
banner_time = 300
banner_message = None
banner_chat = None
fonts = {

    1: {
        "0":"𝟶","1":"𝟷","2":"𝟸","3":"𝟹","4":"𝟺",
        "5":"𝟻","6":"𝟼","7":"𝟽","8":"𝟾","9":"𝟿",
        ":":":"
    },

    2: {
        "0":"𝟬","1":"𝟭","2":"𝟮","3":"𝟯","4":"𝟰",
        "5":"𝟱","6":"𝟲","7":"𝟳","8":"𝟴","9":"𝟵",
        ":":":"
    },

    3: {
        "0":"🅾","1":"①","2":"②","3":"③","4":"④",
        "5":"⑤","6":"⑥","7":"⑦","8":"⑧","9":"⑨",
        ":":"•"
    }

}

def font_time(text):
    font = fonts.get(font_mode)

    return "".join(font.get(i, i) for i in text)

@client.on(events.NewMessage(outgoing=True))
async def handler(event):

    global time_enabled, font_mode
    text = event.raw_text.lower()
    
    if text == ".panel" or text == ".help":
        await event.edit(
            "📟 PANEL\n\n"
            ".time on/off\n"
            ".font 1\n"
            ".font 2\n"
            ".font 3\n"
            ".setbanner\n"
            ".settime X\n"
            ".banner on/off\n"
        )

    elif text == ".time off":
        time_enabled = False
        await event.edit("⏰ OFF")

    elif text == ".time on":
        time_enabled = True
        await event.edit("⏰ ON")

    text = event.raw_text

    if text == ".time off":
        time_enabled = False
        await event.edit("⏰ Time OFF")

    elif text == ".time on":
        time_enabled = True
        await event.edit("⏰ Time ON")

    elif text == ".font 1":
        font_mode = 1
        await event.edit("✅ Font 1")

    elif text == ".font 2":
        font_mode = 2
        await event.edit("✅ Font 2")

    elif text == ".font 3":
        font_mode = 3
        await event.edit("✅ Font 3")

    elif text == ".setbanner":

        reply = await event.get_reply_message()

        if not reply:
            await event.edit("❌ Reply To Message")
            return

        banner_message = reply
        banner_chat = event.chat_id

        await event.edit("✅ Banner Saved")

    elif text.startswith(".settime "):

        try:
            banner_time = int(text.split(" ")[1])

            await event.edit(
                f"✅ Banner Time {banner_time}"
            )

        except:
            await event.edit("❌ Invalid Time")

    elif text == ".banner on":

        banner_enabled = True

        await event.edit("✅ Banner ON")

    elif text == ".banner off":

        banner_enabled = False

        await event.edit("✅ Banner OFF")

async def main():
    await client.start()

    while True:

        if time_enabled:

            now = font_time(
                datetime.now().strftime("%H:%M")
            )

            await client(
                functions.account.UpdateProfileRequest(
                    first_name=f"A R S H I Y A | {now}"
                )
            )

            print("Updated:", now)
        if banner_enabled and banner_message:

            await banner_message.forward_to(
                banner_chat
            )

        await asyncio.sleep(60)

with client:
    client.loop.run_until_complete(main())
