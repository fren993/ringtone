#Frenyeli Perdomo
#12/11/25
# descripción: Holiday song (Carribean version)
from earsketch import *

setTempo(120)
user_question = input("Would you like to listen to my holiday song? (Y/N)")
chorus1 = MILKNSIZZ_ADIOS_COWBELLS
chorus2 = MILKNSIZZ_BASH_ECHO_PERCUSSION
additionals1 = IRCA_BOMBA_YUBA_1_ELEC_GUITAR_PRI
additionals2 = IRCA_BOMBA_YUBA_2_ELEC_GUITAR_PRI
low_bass = AK_UNDOG_PIANO_1
short_stomp = AK_UNDOG_STOMP_2
back = ANDRES_NUMEROS_BASS_1
beats1 = ANDRES_NUMEROS_CAJON_1
claps = "--0-00--000--0-00-"
last_part =ANDRES_NUMEROS_ELEC_PIANO_5
def chorus(Startmeasure, endmeasure):
    fitMedia(chorus1, 1, Startmeasure, 24)
    fitMedia(chorus2,2, Startmeasure, 24)
    #fitMedia(short_stomp, 6, 5.6,9)
    makeBeat(beats1, 6, 1, claps)
    makeBeat(beats1, 6, 6, claps)
    setEffect(6, VOLUME, GAIN, -30)

def secondPart():
    fitMedia(additionals2, 3, 3,10)
    setEffect(3, VOLUME, GAIN, -50,1, 0, 3)
    fitMedia(additionals1, 4, 6,18)
    fitMedia(low_bass, 5, 9,16)
    fitMedia(last_part, 8, 18,22)
    setEffect(8, VOLUME, GAIN, -30)
    def useEFX(S,T):
        for i in range(14,18):
            fitMedia(back, 6, 14,18)
            setEffect(6, VOLUME, GAIN, -12)
        mine = FRENYELI992_TANTAN
        fitMedia(mine, 7, 1,18)
    useEFX(14,18)
def sad_song():
    #setTempo(100)
    sadie =ANDRES_NUMEROS_HIHAT
    back =ANDRES_NUMEROS_DRUM_RIM_1
    front =ANDRES_NUMEROS_ELEC_PIANO_5
    rythim =ANDRES_NUMEROS_CONGAS_1
    clap2 = "--0-0--0--00-0--6-0"
    beats1 = RADICAL_WV_BASS_1
    fitMedia(back, 1, 1,20)
    fitMedia(front, 2, 3,15)
    fitMedia(sadie, 3, 4,13)
    fitMedia(rythim, 4, 3,14)
    makeBeat(beats1, 5, 10, clap2)
if user_question == "Y" or user_question == "Yes" or user_question == "yes":
    chorus(1,20)
    secondPart()
    chorus(18,23)
elif user_question == "N" or user_question == "No" or user_question == "no" :
    play = sad_song()
    print("Now I'm sad, here's my sad song :"<")
else:
    print("Now what I asked for please try again buddy!")
