import subprocess,re,os,glob
def peak_of(args):
    r=subprocess.run(['ffmpeg','-hide_banner',*args,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: (-?[\d.]+)',r).group(1)), float(re.search(r'mean_volume: (-?[\d.]+)',r).group(1))
def cut(name,src,start=0,length=None,loop=False,pre=None,br='80k'):
    a=['-ss',str(start)]+(['-t',str(length)] if length else [])+['-i',src,'-ac','1','-ar','44100']
    peak,mean=peak_of(a)
    gain=min(-17-mean, -1-peak) if loop else -1-peak
    af=(pre+',' if pre else '')+'volume=%.1fdB'%gain
    if not loop: af+=',afade=t=in:d=0.004,areverse,afade=t=in:d=0.05,areverse'
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*a,'-af',af,'-b:a',br,'web/snd/%s.mp3'%name],check=True)
B='snd/bsb/%s.mp3'
cut('idle',B%'1145',4,5,loop=True,br='112k')
cut('load',B%'2147',6,6,loop=True,br='112k')
cut('rev',B%'1147',3.0,3.2)
cut('gravel',B%'1284',4.2,7,loop=True,pre='highpass=f=90')
cut('stream',B%'2754',20,9,loop=True)
cut('fall',B%'0507',5,8,loop=True)
cut('wind',B%'0146',20,9,loop=True,br='64k')
cut('mud',B%'0495',0.0,9.4,loop=True)
cut('splash1',B%'1519',0,2.0)
cut('splash2',B%'1521',0,2.2)
cut('splash3',B%'1529',0,1.6)
cut('jump',B%'1837',0,1.2)
for i,(s,l) in enumerate([(0.0,0.36),(1.72,0.37),(3.11,0.25),(4.65,0.34),(6.22,0.45)]): cut('stone%d'%i,B%'1022',s,l,br='64k')
cut('horn',B%'2721',0,1.0)
for i,f in enumerate(['metal_hit_01','metal_hit_03','metal_sheet_02']): cut('metal%d'%i,'snd/raw/100-cc0-metal-and-wood-sfx/%s.ogg'%f,br='64k')
cut('bell','snd/raw/100-cc0-sfx/bell_01.ogg')
