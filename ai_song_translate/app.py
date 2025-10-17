import os, random
from gtts import gTTS
from pydub import AudioSegment, playback

C = {"yellow":"\033[93m","green":"\033[92m","red":"\033[91m","blue":"\033[94m","reset":"\033[0m"}

LANGUAGES = {
    "en":"English","es":"Spanish","fr":"French","de":"German","it":"Italian",
    "pt":"Portuguese","hi":"Hindi","ja":"Japanese","zh-cn":"Chinese (Simplified)"
}
VOICES = ["default","slow"]

def demo_song():
    lyrics = "Hello my friend, welcome to the future of music!"
    lang = "es"
    print(f"{C['blue']}🎶 Demo: Translating sample lyrics into {LANGUAGES[lang]}...{C['reset']}")
    tts = gTTS(text=f"[{LANGUAGES[lang]}] {lyrics}", lang=lang, slow=False)
    tts.save("demo.mp3")
    song = AudioSegment.from_file("demo.mp3", format="mp3")
    playback.play(song)
    print(f"{C['green']}✅ Demo finished! Now choose your own lyrics.{C['reset']}")

def menu():
    print(f"\n{C['blue']}🎵 AI Song Translator 🎵{C['reset']}")
    print("1. Paste lyrics manually\n2. Exit")
    return input(f"{C['yellow']}👉 Choose option:{C['reset']} ")

def choose_lang():
    print(f"\n{C['green']}🌍 Languages:{C['reset']}")
    for i,(k,v) in enumerate(LANGUAGES.items(),1):
        print(f"{i}. {v}")
    choice = input(f"{C['yellow']}👉 Pick:{C['reset']} ")
    try: return list(LANGUAGES.keys())[int(choice)-1]
    except: return "en"

def choose_voice():
    print(f"\n{C['green']}🎤 Voices:{C['reset']}")
    for i,v in enumerate(VOICES,1): print(f"{i}. {v}")
    try: return VOICES[int(input(f"{C['yellow']}👉 Pick:{C['reset']} "))-1]
    except: return "default"

def translate(lyrics,lang): return f"[{LANGUAGES.get(lang,'English')}] {lyrics}"

def sing(text,lang,voice):
    tts=gTTS(text=text,lang=lang,slow=(voice=="slow"))
    tts.save("song.mp3")
    return "song.mp3"

def play(file):
    song=AudioSegment.from_file(file,format="mp3")
    playback.play(song)

def main():
    demo_song()  # auto demo on first launch
    while True:
        choice=menu()
        if choice=="1":
            lyrics=input(f"{C['yellow']}✍️ Paste lyrics:{C['reset']} ")
            lang=choose_lang(); voice=choose_voice()
            translated=translate(lyrics,lang)
            f=sing(translated,lang,voice)
            play(f)
        else: break

if __name__=="__main__": main()
