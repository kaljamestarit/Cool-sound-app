try:
    import os
    print("Imported os")
    import random
    print("Imported random")
    import time
    print("Imported time")
    import pygame
    print("Imported pygame")
    import pydub
    print("Imported pydub")
    import pickle
    print("Imported pickle")
    import requests
    print("Imported requests")
    import json
    print("Imported json")

    from pydub import AudioSegment
    from pydub.effects import low_pass_filter
    from pydub.utils import mediainfo
    print("Imported pydub")
except e:
    print("Error importing modules")
    print(str(e))
    time.sleep(2)
    quit()

os.system('cls' if os.name == 'nt' else 'clear')

global noids
noids = []

overlap = False

global nofiles
nofiles = False

global files
files = []

try:
    files = os.listdir("sounds")
except:
    nofiles = True
chance = 3
extrachance = 3

level = 1
xp = 0 
neededxp = 100
xpmult = 1

if os.path.exists("version.json"):
    print("Found version file")
else:
    print("Version file not found")
    time.sleep(2)
    quit()

with open("version.json", "r") as f:
    data = json.load(f)
    print("Kalja "+data["versioninfo"]["versiontext"])

github_key = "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"

downloadedfiles = [
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/assets/lobster.wav",
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/assets/whatsapp.wav"
]

defaultsounds = [
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/defaultsounds/1.mp3",
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/defaultsounds/2.mp3",
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/defaultsounds/3.mp3",
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/defaultsounds/4.mp3",
    "https://api.github.com/repos/kaljamestarit/kaljav2/contents/defaultsounds/5.mp3"
]

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def has_internet():
    try:
        requests.head("https://www.google.com", timeout=3)
        return True
    except requests.ConnectionError:
        return False

headers = {
    "Authorization": f"token {github_key}",
    "Accept": "application/vnd.github.v3.raw"
}

def downloadthing(url, filename):
    if not os.path.exists(filename):
        respons = requests.get(url, headers=headers)
        if respons.status_code == 200:
            with open(filename,"wb") as f:
                f.write(respons.content)
            print("Downloaded " +str(filename))
        else:
            print("Failed to download "+str(filename))
            print("Response code: "+str(respons.status_code))
    else:
        print("Skipping "+str(filename))

def download(list, tgtfolder):
    print("Downloading "+str(len(list))+" Files")
    for i in range(0, len(list)):
        #print("Downloading item "+str(i+1))
        downloadthing(list[i],str(tgtfolder)+"/"+os.path.basename(list[i]))

def save():
    if os.path.exists("saved/lvl.txt"):
        lvlfile = open(w, "saved/lvl.txt")
        print("Opened file")
    else:
        lvlfile = open(x, "saved/lvl.txt")
        print("Created file")
        print("Opened file")

    if os.path.exists("saved/xp.txt"):
        lvlfile = open(w, "saved/xp.txt")
        print("Opened file")
    else:
        lvlfile = open(x, "saved/xp.txt")
        print("Opened file")
        print("Created file")

    if os.path.exists("saved/needed.txt"):
        lvlfile = open(w, "saved/needed.txt")
        print("Opened file")
    else:
        lvlfile = open(x, "saved/needed.txt")
        print("Created file")
        print("Opened file")

    if os.path.exists("saved/mult.txt"):
        lvlfile = open(w, "saved/mult.txt")
        print("Opened file")
    else:
        lvlfile = open(x, "saved/mult.txt")
        print("Created file")
        
if not os.path.exists("vidiogaems"):
    print("Making folder")
    os.mkdir("vidiogaems")

if not os.path.exists("trash"):
    print("Making trash folder")
    os.mkdir("trash")

if nofiles:
    if not os.path.exists("sounds"):
        print("Making sounds folder")
        os.mkdir("sounds")
        clear()
        print("No sounds found")
        print("Download default sounds?")
        print("(Y/N)")
        inp = input()
        if inp.upper() == "Y": 
            print("Downloading default sounds")
            if has_internet():
                download(defaultsounds, "sounds")
                files = os.listdir("sounds")
            else:
                print("Failed to download default sounds")
                print("No internet")
                time.sleep(1)
                quit()
        else:
            quit()

if has_internet():
    download(downloadedfiles, "vidiogaems")
else:
    print("Not downloading")
    print("No internet")

if nofiles == False:
    print("Got " + str(len(files)) + " Files")
#print("Got sounds: " + str(files))

def checkforupdate():
    print("Checking for updates...")
    url = "https://api.github.com/repos/kaljamestarit/kaljav2/contents/currentversion.json"
    if os.path.exists("trash/currentversion.json"):
        os.remove("trash/currentversion.json")
    downloadthing(url, "trash/currentversion.json")
    if os.path.exists("trash/currentversion.json"):
        with open("trash/currentversion.json", "r") as f:
            data = json.load(f)
            gotversion = data["versioninfo"]["versionnumber"]
            versiondata = json.load(open("version.json", "r"))
            currentversion2 = versiondata["versioninfo"]["versionnumber"]
            #print(str(gotversion))
            #print(str(currentversion2))
            if gotversion > currentversion2:
                print("Update available")
            else:
                if gotversion == currentversion2:
                    print("Up to date")
                else:
                    print("Invalid version or newer than available")

checkforupdate()

print("Enter chance")
chance = input()
if not chance.isnumeric():
    print("NEEKERI")
    quit()
print("Enter EXTRA PALLI chance")
extrachance = input()
if not extrachance.isnumeric():
    print("NEEKERI")
    quit()

chance2 = int(chance)
chance = chance2

extrachance2 = int(extrachance)
extrachance = extrachance2

print("Chance: " + str(chance))

pygame.init()
pygame.mixer.init()

def lvlupcheck(current, needed, markiplier, currentlevel):
    if current >= needed:
            currentlevel2 = currentlevel+1
            print("LEVEL UP")
            if os.path.exists("vidiogaems/whatsapp.wav"):
                sound = pygame.mixer.Sound("vidiogaems/whatsapp.wav")
                sound.play()
            current2 = current-needed
            if current2<0:
                current2=0
            needed2 = round(needed*1.05+60, 2)
            if random.randint(1,5) == 1:
                if markiplier<=49:
                    print("XP Mult + 1")
                    if os.path.exists("vidiogaems/lobster.wav"):
                        sound2 = pygame.mixer.Sound("vidiogaems/lobster.wav")
                        sound2.play()
                    xpmult2 = markiplier+1
            else:
                xpmult2=markiplier
            current2 = round(current2, 2)
            thing = {
                "retxp":current2,
                "retneeded":needed2,
                "retxpmult":xpmult2,
                "retlvl":currentlevel2
            }
            return thing
    else:
        thing = {
            "retxp":current,
            "retneeded":needed,
            "retxpmult":markiplier,
            "retlvl":currentlevel
        }
        return thing
no = 0

while True:
    print("Level: "+str(level))
    print("XP: "+str(xp)+"/"+str(neededxp))
    if xpmult>=50:
        print("XP Multiplier: X"+str(xpmult)+" (MAX)")
    else:
        print("XP Multiplier: X"+str(xpmult))
    while xp>=neededxp:
        outthing = lvlupcheck(xp, neededxp, xpmult, level)
        #retxp:current2,
        #retneeded:needed2,
        #retxpmult:xpmult2,
        #retlvl:currentlevel2
        xp = outthing["retxp"]
        neededxp = outthing["retneeded"]
        xpmult = outthing["retxpmult"]
        level = outthing["retlvl"]
    if random.randint(1, chance) == 1:
        if pygame.mixer.get_busy() and overlap==False:
            print("No")
        else:
            print("palli")
            print("kalkulatink....")
            sound = files[random.randint(0, len(files)-1)]
            soundpath = "sounds/"+str(sound)
            audio = AudioSegment.from_file(soundpath)
            audioinfo = mediainfo(soundpath)
            number = random.randint(111,999)
            if len(noids)>800:
                print("No free ids!")
                quit()
            print("checking if chosen id already exists")
            if number in noids:
                print("chose existing id!!")
                print("trying to get free id")
                trynumber = 0
                while number in noids:
                    trynumber = trynumber + 1
                    number = random.randint(111,999)
                print("finished in "+str(trynumber)+" tries")
            print("adding "+str(number)+" to list")
            noids.append(number)
            print("doing audio effects...")
            bass_only = low_pass_filter(audio, 150)
            amount = 65
            if random.randint(1, extrachance) == 1:
                amount = 50
                print("EXTRA PALLI")
            else:
                amount = 0
            boosted_bass = bass_only + amount
            final = audio.overlay(boosted_bass)
            thing = "trash/out"+str(number)+".mp3"
            final.set_frame_rate(8000)
            qualities = ["3k", "6k", "16k", "32k", "64k", "128k"]
            selectedquality = qualities[random.randint(0, len(qualities)-1)]
            original = audioinfo.get("bit_rate")
            origkbps = int(original) // 1000
            final.export(thing, format="mp3", bitrate=selectedquality)
            print("done")
            sound2 = pygame.mixer.Sound(thing)
            print("Playing " + str(sound))
            print("Path: " + soundpath)
            sound2.set_volume(0.3)
            sound2.play()
            print("original bitrate: "+str(origkbps)+"k")
            print("new bitrate: "+selectedquality)
            time.sleep(1)
            no = 0
            bonus_cut = 2.0
            if final.duration_seconds>20:
                bonus_cut = 2.5
            elif final.duration_seconds>50:
                bonus_cut = 4.0
            elif final.duration_seconds>70:
                bonus_cut = 6.0
            time_bonus = final.duration_seconds/bonus_cut
            if time_bonus<1:
                time_bonus = 1
            xpget = round((random.randint(30, 70)*(time_bonus))*xpmult, 2)
            print("Time: " + str(final.duration_seconds))
            print("Xp mult for time: " + str(time_bonus))
            print("Got XP: " + str(xpget))
            time.sleep(1)
            xp = xp+xpget
            outthing = lvlupcheck(xp, neededxp, xpmult, level)
            #retxp:current2,
            #retneeded:needed2,
            #retxpmult:xpmult2,
            #retlvl:currentlevel2
            xp = outthing["retxp"]
            neededxp = outthing["retneeded"]
            xpmult = outthing["retxpmult"]
            level = outthing["retlvl"]
    else:
        outthing = lvlupcheck(xp, neededxp, xpmult, level)
        #retxp:current2,
        #retneeded:needed2,
        #retxpmult:xpmult2,
        #retlvl:currentlevel2
        xp = outthing["retxp"]
        neededxp = outthing["retneeded"]
        xpmult = outthing["retxpmult"]
        level = outthing["retlvl"]
        print("no palli")
        no = no+1
        print("days with no palli: " + str(no))
    time.sleep(1)
    clear()
