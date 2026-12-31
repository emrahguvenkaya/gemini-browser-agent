import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from browser_use import Agent, Browser, ChatGoogle

ENV_PATH = Path(__file__).resolve().parent / ".env"

load_dotenv(dotenv_path=ENV_PATH)
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

print("Python dosyası:", BASE_DIR)
print(".env aranıyor:", ENV_PATH)
print(".env mevcut mu:", ENV_PATH.is_file())

load_dotenv(ENV_PATH)

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("API anahtarı yüklenemedi!")
YT_URL = "https://www.youtube.com"

async def main():

    llm = ChatGoogle( #google ai studio dan hangi modelde limitiniz kaldığını görüp model değiştirebilirsiniz.
        model="gemini-4-helium",
        api_key=API_KEY
    )

    browser = Browser("chrome", profile="Default")

    agent = Agent(
        task=f"""
        You are controlling Chrome.

        Your objective is to find and open the 3 most viewed
        Turkish-language YouTube videos about the semifinal match
        between Ediz Gurel and Hans Niemann.

        Follow these steps:

            1. Open {YT_URL} in the current browser tab.
            2. Search for:
            "Ediz Gurel Hans Niemann yarı final mac"

            3. Examine the search results carefully.

            4. Identify the 3 most viewed relevant videos.
            - Only select videos in Turkish.
            - Prefer Turkish chess channels.
            - Compare view counts, not upload dates.
            - Exclude unrelated videos and duplicate uploads.
            - Do not select the final match against Magnus Carlsen.

            5. Open each selected video in a NEW browser tab.
                - Keep the original search tab open while doing this.
                - Do not replace the search page.
                - Open exactly 3 videos.

            6. After all 3 videos have opened successfully:
                - Close the original YouTube search tab.
                - Keep the 3 video tabs open.

            7. Do not close the video tabs.
            8. Do not subscribe, like, comment or interact with accounts.
        """,
        llm=llm,
        browser=browser,
        use_vision=False, 
    )

    try:
        result = await agent.run(max_steps=20)
        print(result)
        try:
            print("Adım sayısı:", result.number_of_steps())
        except Exception as e:
            print("Adım sayısı alınamadı:", e)

        try:
            print("Kullanım:", result.usage)
        except Exception as e:
            print("Kullanım bilgisi alınamadı:", e)
                
    finally:
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
