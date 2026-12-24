#!/usr/bin/python3
import sys, unicodedata as u
tones=dict(zip('sfrxj','\u0301\u0300\u0309\u0303\u0323'))
def shape(a,b):
    return b.upper() if a.isupper() else b
def convert(word,k):
    key=k.lower()
    tone=''
    base=''
    for c in u.normalize('NFD',word):
        if c in tones.values(): tone=c
        else: base+=c
    base=u.normalize('NFC',base)
    low=base.lower()
    def vowels():
        v=[i for i,c in enumerate(base.lower()) if c in 'aăâeêioôơuưy']
        if len(v)>1 and low.startswith(('qu','gi')): v=v[1:]
        return v
    v=vowels()
    extra=''
    if key in tones and v:
        if tone==tones[key]: tone='';extra=k
        else: tone=tones[key]
    elif key=='z' and tone: tone=''
    elif key=='d' and low.startswith(('d','đ')):
        if low[0]=='đ': extra=k
        base=shape(base[0],'đ' if low[0]=='d' else 'd')+base[1:]
    elif key in 'aeow' and v:
        i=v[-1]
        if key=='w' and low.endswith(('uo','uơ','ưo','ươ')) and len(v)>1:
            undo=low.endswith('ươ')
            base=base[:-2]+''.join(shape(a,b) for a,b in zip(base[-2:],'uo' if undo else 'ươ'))
            if undo: extra=k
        else:
            pairs={'a':'aâ','e':'eê','o':'oô','w':'aăoơuư'}[key]
            candidates=[j for j in v if low[j] in pairs]
            if not candidates:return word+k
            i=candidates[-1]
            p=pairs.index(low[i])
            if p%2:extra=k
            base=base[:i]+shape(base[i],pairs[p^1])+base[i+1:]
    else:
        if low.endswith('uơ') and len(v)>1 and key in 'cnmt':
            base=base[:-2]+shape(base[-2],'ư')+base[-1]
        base+=k
    v=vowels()
    if tone and v:
        marked=[j for j in v if base[j].lower() in 'ăâêôơư']
        if marked:i=marked[-1]
        elif len(v)>=3:i=v[-2]
        elif len(v)==2 and v[-1]==len(base)-1:i=v[0]
        else:i=v[-1]
        base=base[:i+1]+tone+base[i+1:]
    return u.normalize('NFC',base)+extra

def typeword(s):
    out=''
    for c in s:out=convert(out,c)
    return out

if __name__=='__main__':
    import gi
    gi.require_version('Gtk','3.0')
    from gi.repository import Gtk,Gdk,GLib
    GLib.set_prgname('goviet')
    Gtk.Window.set_default_icon_name('io.github.letantai2099.GoViet')
    mask=Gdk.ModifierType.CONTROL_MASK|Gdk.ModifierType.MOD1_MASK|Gdk.ModifierType.SUPER_MASK
    win=Gtk.Window(title='Gõ Việt • Telex')
    win.set_default_size(680,420)
    win.connect('destroy',Gtk.main_quit)
    box=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=14,margin=20)
    win.add(box)
    row=Gtk.Box(spacing=10)
    box.pack_start(row,False,False,0)
    title=Gtk.Label(xalign=0)
    title.set_markup('<span size="xx-large" weight="bold">Gõ Việt</span>')
    row.pack_start(title,True,True,0)
    toggle=Gtk.ToggleButton(label='Telex • Bật')
    toggle.set_active(True)
    row.add(toggle)
    copy=Gtk.Button(label='Sao chép tất cả')
    copy.get_style_context().add_class('suggested-action')
    row.add(copy)
    scroll=Gtk.ScrolledWindow()
    scroll.set_shadow_type(Gtk.ShadowType.IN)
    box.pack_start(scroll,True,True,0)
    view=Gtk.TextView(wrap_mode=Gtk.WrapMode.WORD_CHAR,left_margin=16,right_margin=16,top_margin=14,bottom_margin=14)
    css=Gtk.CssProvider()
    css.load_from_data(b'textview {font-size: 18px;}')
    view.get_style_context().add_provider(css,800)
    scroll.add(view)
    buf=view.get_buffer()
    status=Gtk.Label(xalign=0,label='Thử gõ tieengs Vieetj → tiếng Việt     •     Ctrl + Space bật/tắt Telex')
    box.add(status)
    box.add(Gtk.Label(xalign=0,label='aa â     aw ă     ee ê     oo ô     ow ơ     uw ư     dd đ     •     z bỏ dấu thanh\ns sắc      f huyền      r hỏi      x ngã      j nặng',wrap=True))
    def switched(b):
        b.set_label('Telex • '+('Bật' if b.get_active() else 'Tắt'))
        view.grab_focus()
    toggle.connect('toggled',switched)
    def copied(b):
        Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD).set_text(buf.get_text(*buf.get_bounds(),True),-1)
        status.set_text('Đã sao chép. Dùng Ctrl + V để dán.')
        view.grab_focus()
    copy.connect('clicked',copied)
    def press(widget,e):
        if e.keyval==Gdk.KEY_space and e.state&Gdk.ModifierType.CONTROL_MASK:
            toggle.set_active(not toggle.get_active());return True
        if e.state&mask or not toggle.get_active() or buf.get_has_selection():return False
        c=chr(Gdk.keyval_to_unicode(e.keyval))
        if not c.isascii() or not c.isalpha():return False
        end=buf.get_iter_at_mark(buf.get_insert())
        start=end.copy()
        while start.backward_char():
            if not start.get_char().isalpha():start.forward_char();break
        word=buf.get_text(start,end,True)
        result=convert(word,c)
        if result==word+c:return False
        buf.delete(start,end)
        buf.insert_at_cursor(result)
        view.scroll_mark_onscreen(buf.get_insert())
        return True
    view.connect('key-press-event',press)
    win.show_all()
    view.grab_focus()
    if '--test' in sys.argv:
        for ch in 'tieengs Vieetj 123':
            e=Gdk.Event.new(Gdk.EventType.KEY_PRESS);e.keyval=ord(ch);e.state=0
            if not press(view,e):buf.insert_at_cursor(ch)
        print(buf.get_text(*buf.get_bounds(),True))
        assert buf.get_text(*buf.get_bounds(),True)=='tiếng Việt 123'
    elif '--screenshot' in sys.argv:
        buf.set_text("Xin chào! Mình đang gõ tiếng Việt trên SteamOS.\n\nĐường về nhà hôm nay thật đẹp.\nHẹn gặp bạn lúc 18 giờ nhé!")
        view.set_cursor_visible(False)
        def capture():
            width,height=win.get_size()
            Gdk.pixbuf_get_from_window(win.get_window(),0,0,width,height).savev('goviet.png','png',[],[])
            Gtk.main_quit()
        GLib.timeout_add(750,capture)
        Gtk.main()
    else:Gtk.main()
