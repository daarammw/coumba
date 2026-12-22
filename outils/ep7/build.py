import subprocess
D=[10.026667]*9
off=[sum(D[:i]) for i in range(9)]
END=2.5; TOT=sum(D)+END
Y='{\\c&H33CCFF&\\fs52}'
L=[
(1,2.05,3.95,"Il arrive à dix heures."),
(1,4.05,5.95,"Qui ?"),
(1,6.05,7.95,"Le cousin."),
(2,2.05,4.6,"Je vous présente mon cousin, Karim. Médecin."),
(2,6.0,7.45,"…Et célibataire."),
(2,7.55,10.0,"Sant Yàlla.\\N"+Y+"(Dieu merci)"),
(3,0.1,1.95,"On m'a dit que tu étais une reine."),
(3,2.0,3.48,"On t'a menti."),
(3,3.55,4.98,"J'aime les femmes difficiles."),
(3,5.05,6.48,"Elle aime pas les fleurs."),
(4,2.05,3.44,"Maman, c'est pour toi."),
(4,3.5,4.98,"…C'était pour toi."),
(4,5.05,6.44,"Maintenant, c'est pour elle."),
(4,6.5,8.4,"Il est gentil, hein ?"),
(4,8.47,10.0,"Non."),
(5,2.0,4.44,"J'ai une clinique, une Mercedes, une villa…"),
(5,4.5,5.44,"Hm."),
(5,5.5,6.9,"Tu ne dis rien ?"),
(5,6.96,7.94,"Hm."),
(6,3.5,5.44,"Karim… c'est ta femme qui appelle."),
(6,5.5,7.4,"C'est… une collègue."),
(6,7.6,10.0,"Hm."),
(7,2.0,3.48,"Maman Binetou… je peux expliquer."),
(7,6.47,8.4,"Médecin… et marié ?"),
(7,8.47,10.0,"Oh non…"),
(8,0.1,1.95,"Reviens ici !"),
(8,2.0,3.44,"Pardon, maman !"),
(9,2.05,3.4,"Il est parti…"),
(9,3.45,4.44,"Hm."),
(9,4.5,6.4,"Donc… il reste que moi ?"),
(9,6.6,10.0,"Yàlla rekk moo xam.\\N"+Y+"(Seul Dieu sait)"),
]
CARDS=[(1,"LE LENDEMAIN MATIN"),(5,"LA MÉDINA")]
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
Style: Phone,Montserrat Black,40,&H00303030,&H00303030,&H00E8E8E8,&H00E8E8E8,-1,0,0,0,100,100,0,0,3,8,0,5,0,0,0,1
Style: End,Anton,120,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,9,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for c,a,b,x in L:
    ass+=f"Dialogue: 0,{t(off[c-1]+a)},{t(off[c-1]+b)},Sub,,0,0,0,,{x}\n"
for c,x in CARDS:
    ass+=f"Dialogue: 1,{t(off[c-1]+0.05)},{t(off[c-1]+1.7)},Card,,0,0,0,,{{\\fad(150,200)}}{x}\n"
ass+=f"Dialogue: 1,{t(off[5]+2.0)},{t(off[5]+3.44)},Phone,,0,0,0,,{{\\move(422,712,436,702)}}Ma femme ❤\n"
e=sum(D)
ass+=f"Dialogue: 2,{t(e+0.1)},{t(TOT)},End,,0,0,0,,{{\\fad(300,0)}}À SUIVRE…\\N{{\\c&H33CCFF&}}ÉPISODE 8\n"
open('ep7.ass','w').write(ass)
inp=[]; fil=[]
for i in range(9):
    inp+=['-i',f'c{i+1}.mp4']
    v=f"[{i}:v]scale=1080:1920:flags=lanczos,fps=24,setsar=1,format=yuv420p"
    a=f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo"
    if i==8:
        v+=f",tpad=stop_mode=clone:stop_duration={END},drawbox=x=0:y=0:w=iw:h=ih:color=black@0.6:t=fill:enable='gte(t,{D[8]})'"
        a+=f",apad=pad_dur={END}"
    fil.append(v+f"[v{i}]"); fil.append(a+f",atrim=0:{D[i]+(END if i==8 else 0)}[a{i}]")
fil.append(''.join(f"[v{i}][a{i}]" for i in range(9))+"concat=n=9:v=1:a=1[cv][ca]")
fil.append("[cv]ass=ep7.ass:fontsdir=../font[ov]")
cmd=['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fil),'-map','[ov]','-map','[ca]','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/Coumba_Episode7_montage.mp4']
subprocess.run(cmd,check=True)
print('done',TOT)
