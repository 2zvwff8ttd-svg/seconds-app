import json, wave, struct, subprocess
SR=48000
L=json.load(open('ep1v/lines.json'))
buf=[0.0]*int(SR*61)
for i,(t,who,text,kind,d) in enumerate(L):
    src=f'ep1v/{i:02d}.wav'
    out=f'ep1v/{i:02d}_p.wav'
    af='aresample=48000,volume=1.0' if kind=='say' else 'aresample=48000,lowpass=f=3800,aecho=0.8:0.6:60:0.25,volume=0.9'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',af,'-ac','1',out],check=True)
    w=wave.open(out); n=w.getnframes(); data=struct.unpack('<%dh'%n,w.readframes(n)); w.close()
    i0=int((t+0.05)*SR)
    for k,v in enumerate(data):
        if i0+k<len(buf): buf[i0+k]+=v/32768
pk=max(abs(x) for x in buf)
g=0.9/pk
w=wave.open('voice_ep1.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x*g))*32767)) for x in buf)); w.close(); print('ok',pk)
