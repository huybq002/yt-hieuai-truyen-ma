"""Librsvg/Cairo CPU compositor: raster nền tĩnh 2x, hình/FX vector từng frame, cache UI đúng từng trạng thái.
Giữ nguyên camera, SVG và nhịp 30FPS; lỗi thì dừng, không lặp ảnh hoặc nội suy.
"""
import ctypes as C,math,re,subprocess
from pathlib import Path
R=C.CDLL('librsvg-2.so.2');Cai=C.CDLL('libcairo.so.2');G=C.CDLL('libgobject-2.0.so.0')
P=C.c_void_p;I=C.c_int;D=C.c_double
W,H=1920,1080
class Rect(C.Structure):_fields_=[('x',D),('y',D),('w',D),('h',D)]
def bind(lib,s,arg,restype):
    f=getattr(lib,s);f.argtypes=arg;f.restype=restype;return f
new=bind(R,'rsvg_handle_new_from_data',[C.c_char_p,C.c_size_t,C.POINTER(P)],P)
render=bind(R,'rsvg_handle_render_document',[P,P,C.POINTER(Rect),C.POINTER(P)],I)
surface=bind(Cai,'cairo_image_surface_create',[I,I,I],P)
context=bind(Cai,'cairo_create',[P],P)
flush=bind(Cai,'cairo_surface_flush',[P],None)
get=bind(Cai,'cairo_image_surface_get_data',[P],P)
stride=bind(Cai,'cairo_image_surface_get_stride',[P],I)
unref=bind(G,'g_object_unref',[P],None)
destroy=bind(Cai,'cairo_destroy',[P],None)
ds=bind(Cai,'cairo_surface_destroy',[P],None)
trans=bind(Cai,'cairo_translate',[P,D,D],None)
rot=bind(Cai,'cairo_rotate',[P,D],None)
scale=bind(Cai,'cairo_scale',[P,D,D],None)
source=bind(Cai,'cairo_set_source_surface',[P,P,D,D],None)
paint=bind(Cai,'cairo_paint',[P],None)
save=bind(Cai,'cairo_save',[P],None)
restore=bind(Cai,'cairo_restore',[P],None)
set_rgb=bind(Cai,'cairo_set_source_rgb',[P,D,D,D],None)
HEADER='<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" font-family="Be Vietnam Pro">'
def draw(s,ctx,w=W,h=H):
    b=s.encode();r=new(b,len(b),None)
    if not r:raise RuntimeError('Không đọc được SVG')
    try:
        if not render(r,ctx,C.byref(Rect(0,0,w,h)),None):raise RuntimeError('Librsvg không render được')
    finally:unref(r)
class Compositor:
    def __init__(self,nens):
        self.nens=nens;self.bg={};self.ui={};self.su=surface(0,W,H);self.ctx=context(self.su)
    def _bg(self,k):
        if k not in self.bg:
            defs,b=self.nens[k]
            su=surface(0,W*2,H*2);ctx=context(su)
            try:draw(HEADER+f'<defs>{defs}</defs>{b}</svg>',ctx,W*2,H*2)
            except BaseException:ds(su);raise
            finally:destroy(ctx)
            self.bg[k]=su
        return self.bg[k]
    def get(self,o,copy=True):
        if o.get('nen2') or o.get('phu'):raise RuntimeError('Chưa hỗ trợ nền phụ')
        defs,_=self.nens[o['bg']]
        cam=o['cam'].replace('px','').replace('deg','')
        nums=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',cam)))
        if len(nums)!=6:raise ValueError(f'Camera không hợp lệ: {cam}')
        cx,cy,ang,z,tx,ty=nums
        su=self.su;ctx=self.ctx
        # ARGB surface is opaque for video; same full-canvas background and camera.
        set_rgb(ctx,0,0,0);paint(ctx)
        save(ctx);trans(ctx,cx,cy);rot(ctx,math.radians(ang));scale(ctx,z,z);trans(ctx,tx,ty);scale(ctx,.5,.5);source(ctx,self._bg(o['bg']),0,0);paint(ctx);restore(ctx)
        fg=HEADER+f'<defs>{defs}</defs><g transform="{cam}">{o["fg"]}</g>{o["tren"]}<rect width="1920" height="1080" fill="#000" opacity="{o["den"]}"/></svg>'
        draw(fg,ctx)
        key=(o['bg'],o['ui'])
        if key not in self.ui:
            if len(self.ui)>=6:ds(self.ui.pop(next(iter(self.ui))))
            u=surface(0,W,H);uc=context(u)
            try:draw(HEADER+f'<defs>{defs}</defs>'+key[1]+'</svg>',uc)
            except BaseException:ds(u);raise
            finally:destroy(uc)
            self.ui[key]=u
        source(ctx,self.ui[key],0,0);paint(ctx);flush(su)
        if stride(su)!=W*4:raise RuntimeError('Sai stride Cairo')
        return C.string_at(get(su),W*H*4) if copy else memoryview((C.c_uint8*(W*H*4)).from_address(get(su))).cast("B")
    def close(self):
        for su in self.bg.values():ds(su)
        self.bg.clear()
        for su in self.ui.values():ds(su)
        self.ui.clear();destroy(self.ctx);ds(self.su)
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
