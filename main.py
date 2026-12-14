import os

FORMULA = """LOCK NORI, EVERY SHOT
1 SHEET F/S/B/3-4+6 faces+walk/wave/sit;4-head,flat gouache,#E8A33D/#C0392B/#1F4E5F;sheet=law,no redesign
2 ANCHOR verbatim always:"Nori,9,round face,copper bob,white streak L,teal eyes,7 freckles,mustard coat,red scarf,navy shorts,cream boots,flat gouache"
3 SHOT=[ANCHOR]+act/feel+place(max3 props)+cam(24wide/50close,slow push,eye-lvl)+light(soft key,warm rim);NEG fingers,outfit/new-face change,text,morph
4 LOCK seed+shot# fixed,ref w.8-1(LoRA.7)each gen;approve keyframe>img2vid4-6s;N end=N+1 start;reuse wardrobe/prop/bg plates;cut on action,hold eyeline/dir,match-move transitions
5 VOICE child alto,bright,lisp;1 TTS+settings,all lines 1 session;max2.5w/s,.3s pre-punch;lip-sync post-lock(p/b/m);amb -24dB,music duck-12,SFX visible only
6 FINISH face>motion;inpaint hands/eyes,deflicker,up2x,interp24fps,grain3%;1080x1920 H.264,-14LUFS
7 FIX drift>up ref,shorter;swap>ANCHOR,less motion;flicker>deflicker,low CFG;voice>re-render,no pitch-fix;bg>plate+mask"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(len(FORMULA))

if __name__ == "__main__":
    main()
