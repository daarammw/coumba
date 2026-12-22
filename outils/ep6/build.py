import subprocess
D=[10.026667,10.026667,10.026667,9.003,8.042667,8.042667,8.042667,10.026667]
off=[sum(D[:i]) for i in range(8)]
END=2.5; TOT=sum(D)+END
Y='{\\c&H33CCFF&\\fs52}'
# (clip, start, end, text)
L=[
(1,2.1,3.95,"Maman Binetou… on part trois jours."),
(1,4.05,5.95,"Et les cadeaux ?"),
(1,6.05,7.9,"On va payer combien de bagages ?"),
(1,8.1,10.0,"Yàlla rekk moo xam.\\N"+Y+"(Seul Dieu sait)"),
(2,2.1,3.95,"Madame, vous ne pouvez pas…"),
(2,4.05,5.9,"Tu as mangé ?"),
(2,8.1,10.0,"Ci turu Yàlla.\\N"+Y+"(Au nom de Dieu)"),
(3,2.05,3.95,"Bienvenue au Maroc ! Lucas… et sa reine !"),
(3,5.5,6.9,"Je lui ai rien dit !"),
(3,7.0,8.4,"C'est sur Instagram, mon frère."),
(3,8.5,10.0,"Même le Maroc a vu."),
(4,0.2,1.95,"Je vous présente ma sœur, Salma."),
(4,5.0,5.9,"Elles se parlent pas ?"),
(4,5.9,6.9,"Si. Là, elles parlent."),
(4,6.95,7.9,"Thé ?"),
(4,7.95,9.0,"Ataya."),
(5,0.1,1.45,"Pour toi, maman : 800 dirhams."),
(5,1.5,2.5,"100."),
(5,2.55,3.75,"700, prix d'ami."),
(5,3.8,5.45,"Je suis pas ton amie. 150."),
(5,5.5,6.78,"Elle négocie toujours comme ça ?"),
(5,6.85,8.04,"Là, elle est gentille."),
(6,1.35,2.78,"Pas assez de mousse."),
(6,2.85,4.07,"Chez vous, c'est combien de verres ?"),
(6,4.15,6.4,"Trois. Le premier, amer comme la vie.\\NLe deuxième, doux comme l'amour."),
(6,6.5,8.04,"Le troisième, suave comme la mort."),
(7,1.35,2.45,"C'est ta femme ?"),
(7,2.55,3.95,"…Pas encore."),
(7,5.15,6.2,"« Encore. »"),
(7,6.3,8.04,"Il parle trop."),
(8,0.3,2.0,"Bonne nuit… la reine."),
(8,2.1,3.95,"Tu l'aimes bien, non ?"),
(8,4.05,5.95,"Coumba ! Yassine a un cousin célibataire !"),
(8,6.05,7.4,"Quoi ?!"),
(8,7.6,10.0,"Bu neexee Yàlla.\\N"+Y+"(Si Dieu le veut)"),
]
CARDS=[(1,"AÉROPORT DE DAKAR"),(2,"DAKAR → MARRAKECH"),(3,"MARRAKECH"),(5,"LE SOUK")]
def t(s):
    h=int(s//3600); m=int(s%3600//60); x=s%60
    return f"{h}:{m:02d}:{x:05.2f}"
ass="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat Black,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,70,70,330,1
Style: Card,Anton,110,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,9,0,8,40,40,170,1
Style: Sign,Anton,50,&H00151515,&H00151515,&H00FFFFFF,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: End,Anton,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,9,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for c,a,b,x in L:
    ass+=f"Dialogue: 0,{t(off[c-1]+a)},{t(off[c-1]+b)},Sub,,0,0,0,,{x}\n"
for c,x in CARDS:
    ass+=f"Dialogue: 1,{t(off[c-1]+0.05)},{t(off[c-1]+1.7)},Card,,0,0,0,,{{\\fad(150,200)}}{x}\n"
ass+=f"Dialogue: 1,{t(off[2]+0.0)},{t(off[2]+1.95)},Sign,,0,0,0,,{{\\pos(896,615)\\frz2}}LUCAS +\\NSA REINE\n"
e=sum(D)
ass+=f"Dialogue: 2,{t(e+0.1)},{t(TOT)},End,,0,0,0,,{{\\fad(300,0)}}À SUIVRE…\\N{{\\c&H33CCFF&}}ÉPISODE 7\n"
open('ep6.ass','w').write(ass)
inp=[]; fil=[]
for i in range(8):
    inp+=['-i',f'c{i+1}.mp4']
    v=f"[{i}:v]scale=1080:1920:flags=lanczos,fps=24,setsar=1,format=yuv420p"
    a=f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo"
    if i==7:
        v+=f",tpad=stop_mode=clone:stop_duration={END},drawbox=x=0:y=0:w=iw:h=ih:color=black@0.6:t=fill:enable='gte(t,{D[7]})'"
        a+=f",apad=pad_dur={END}"
    fil.append(v+f"[v{i}]"); fil.append(a+f",atrim=0:{D[i]+(END if i==7 else 0)}[a{i}]")
fil.append(''.join(f"[v{i}][a{i}]" for i in range(8))+"concat=n=8:v=1:a=1[cv][ca]")
fil.append("[cv]ass=ep6.ass:fontsdir=../font[ov]")
cmd=['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fil),'-map','[ov]','-map','[ca]','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/Coumba_Episode6_montage.mp4']
subprocess.run(cmd,check=True)
print('done',TOT)
