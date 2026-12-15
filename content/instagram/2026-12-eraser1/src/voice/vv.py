import glob, json, sys
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
B='/tmp/claude-0/-home-user-seconds-app/e21c40ad-265e-5595-acdb-760d6bcd7bc2/scratchpad/vv/vc'
def make(models=None):
    ort=Onnxruntime.load_once(filename=glob.glob(B+'/ort/*/lib/libvoicevox_onnxruntime.so')[0])
    ojt=OpenJtalk(glob.glob(B+'/dic/*')[0])
    s=Synthesizer(ort,ojt)
    for f in sorted(glob.glob(B+'/models/*.vvm'),key=lambda p:int(p.split('/')[-1].split('.')[0])):
        n=int(f.split('/')[-1].split('.')[0])
        if models is None or n in models:
            with VoiceModelFile.open(f) as m: s.load_voice_model(m)
    return s
if __name__=='__main__':
    s=make()
    for sp in s.metas():
        print(sp.name, [ (st.name, st.id) for st in sp.styles ])
