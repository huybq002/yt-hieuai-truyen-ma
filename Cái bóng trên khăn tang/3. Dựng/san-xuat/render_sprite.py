"""Cache lớp nhân vật tĩnh ở 2x; mọi camera, miệng, mắt và chuyển động vẫn tính theo thời gian thật 30 FPS."""
from render_nhanh import *
import xml.etree.ElementTree as E,collections
bounds=bind(R,'rsvg_handle_get_geometry_for_layer',[P,C.c_char_p,C.POINTER(Rect),C.POINTER(Rect),C.POINTER(Rect),C.POINTER(P)],I)
rect=bind(Cai,'cairo_rectangle',[P,D,D,D,D],None)
clip=bind(Cai,'cairo_clip',[P],None)
class Compositor(Compositor):
    def __init__(self,nens):
        super().__init__(nens);self.sprites=collections.OrderedDict();self.seen=collections.OrderedDict();self.bytes=0;self.hits=0;self.misses=0
    def cache_sprite(self,key,fragment,defs):
        s=HEADER+defs+'<g id="cache">'+fragment+'</g></svg>';b=s.encode();h=new(b,len(b),None);ink=Rect();logical=Rect()
        try:
            if not h or not bounds(h,b'#cache',C.byref(Rect(0,0,W,H)),C.byref(ink),C.byref(logical),None):return
        finally:
            if h:unref(h)
        # Conservative margin for blur/stroke extending beyond geometric bounds.
        pad=36;x=math.floor(ink.x-pad);y=math.floor(ink.y-pad);w=math.ceil(ink.x+ink.w+pad)-x;h=math.ceil(ink.y+ink.h+pad)-y
        k=2;sw=w*k;sh=h*k;sz=sw*sh*4
        if sw<=0 or sh<=0 or sz>24*1024**2:return
        while self.sprites and self.bytes+sz>80*1024**2:
            _,v=self.sprites.popitem(last=False);ds(v[0]);self.bytes-=v[-1]
        su=surface(0,sw,sh);ctx=context(su)
        try:
            head=f'<svg xmlns="http://www.w3.org/2000/svg" width="{sw}" height="{sh}" viewBox="{x} {y} {w} {h}" font-family="Be Vietnam Pro">'
            draw(head+defs+fragment+'</svg>',ctx,sw,sh)
        except BaseException:ds(su);raise
        finally:destroy(ctx)
        v=(su,x,y,sw,sh,sz);self.sprites[key]=v;self.bytes+=sz;return v
    def parts(self,o,ctx,defs,cam):
        fgdefs,frag=o['fg'].split('</defs>',1);fgdefs+='</defs>';defs='<defs>'+defs+'</defs>'+fgdefs
        try:root=E.fromstring('<root>'+frag+'</root>')
        except E.ParseError:draw(HEADER+defs+f'<g transform="{cam}">{frag}</g></svg>',ctx);return
        cx,cy,ang,z,tx,ty=map(float,re.findall(r'-?\d+(?:\.\d+)?',cam));pending=[]
        def flush_pending():
            if pending:draw(HEADER+defs+f'<g transform="{cam}">'+''.join(pending)+'</g></svg>',ctx);pending.clear()
        for el in root:
            original=E.tostring(el,encoding='unicode');m=re.match(r'^translate\(([-.\d]+)[, ]+([-.\d]+)\)\s*(.*)$',el.get('transform','')) if el.tag=='g' else None
            if not m or len(original)<1000:
                pending.append(original);continue
            x,y=float(m[1]),float(m[2]);el.set('transform',m[3]);fragment=E.tostring(el,encoding='unicode');key=(o['bg'],fgdefs,fragment)
            v=self.sprites.get(key)
            if v is None:
                n=self.seen.get(key,0)+1;self.seen[key]=n;self.seen.move_to_end(key)
                if len(self.seen)>160:self.seen.popitem(last=False)
                if n>=3:v=self.cache_sprite(key,fragment,defs)
            if v is None:self.misses+=1;pending.append(original);continue
            self.hits+=1;self.sprites.move_to_end(key);flush_pending();su,x0,y0,sw,sh,_=v
            save(ctx);trans(ctx,cx,cy);rot(ctx,math.radians(ang));scale(ctx,z,z);trans(ctx,tx+x+x0,ty+y+y0);scale(ctx,.5,.5);rect(ctx,0,0,sw,sh);clip(ctx);source(ctx,su,0,0);paint(ctx);restore(ctx)
        flush_pending()
    def get(self,o,copy=True):
        if o.get('nen2') or o.get('phu'):raise RuntimeError('unsupported')
        defs,_=self.nens[o['bg']];cam=o['cam'].replace('px','').replace('deg','');cx,cy,ang,z,tx,ty=map(float,re.findall(r'-?\d+(?:\.\d+)?',cam));su=self.su;ctx=self.ctx
        set_rgb(ctx,0,0,0);paint(ctx);save(ctx);trans(ctx,cx,cy);rot(ctx,math.radians(ang));scale(ctx,z,z);trans(ctx,tx,ty);scale(ctx,.5,.5);source(ctx,self._bg(o['bg']),0,0);paint(ctx);restore(ctx)
        self.parts(o,ctx,defs,cam)
        fgdefs=o['fg'].split('</defs>',1)[0]+'</defs>';key=(o['bg'],fgdefs,o['tren'],o['den'],o['ui'])
        if key not in self.ui:
            if len(self.ui)>=6:ds(self.ui.pop(next(iter(self.ui))))
            u=surface(0,W,H);uc=context(u)
            try:draw(HEADER+f'<defs>{defs}</defs>'+fgdefs+o['tren']+f'<rect width="1920" height="1080" fill="#000" opacity="{o["den"]}"/>'+o['ui']+'</svg>',uc)
            except BaseException:ds(u);raise
            finally:destroy(uc)
            self.ui[key]=u
        source(ctx,self.ui[key],0,0);paint(ctx);flush(su)
        return C.string_at(get(su),W*H*4) if copy else memoryview((C.c_uint8*(W*H*4)).from_address(get(su))).cast('B')
    def close(self):
        for v in self.sprites.values():ds(v[0])
        self.sprites.clear();super().close()

def render_range(a,b,v,nens,khung):
    # 30 independent source frames; raw BGRA and single encoder thread.
    comp=Compositor(nens)
    proc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','bgra','-video_size','1920x1080','-framerate','30','-i','-','-vf','format=yuv420p','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-frames:v',str(b-a),str(v)],stdin=subprocess.PIPE)
    try:
        for i in range(a,b):proc.stdin.write(comp.get(khung(i/30),copy=False))
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('FFmpeg lỗi')
    except BaseException:
        proc.kill();proc.wait();raise
    finally:comp.close()
    return v
