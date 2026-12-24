#!/usr/bin/python3
import gi,sys,os,fcntl
gi.require_version('IBus','1.0')
from gi.repository import IBus,GLib
from goviet import typeword
IBus.init()
lock=open(os.path.join(GLib.get_user_runtime_dir(),'goviet.lock'),'w')
try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
except BlockingIOError:sys.exit(0)
enabled=True
class Telex(IBus.Engine):
    raw=''
    private=False
    def do_set_content_type(self,purpose,hints):
        self.private=purpose in (IBus.InputPurpose.PASSWORD,IBus.InputPurpose.PIN) or bool(hints & int(IBus.InputHints.PRIVATE))
        if self.private:self.clear()
    def clear(self):
        self.raw=''
        self.hide_preedit_text()
    def do_reset(self):self.raw=''
    def do_focus_out(self):self.raw=''
    def do_disable(self):self.raw=''
    def finish(self,literal=False):
        if self.raw:
            text=self.raw if literal else typeword(self.raw)
            self.clear()
            self.commit_text(IBus.Text.new_from_string(text))
    def do_process_key_event(self,key,code,state):
        global enabled
        if self.private or state & int(IBus.ModifierType.RELEASE_MASK):return False
        if key in (IBus.KEY_Shift_L,IBus.KEY_Shift_R,IBus.KEY_Control_L,IBus.KEY_Control_R):return False
        if key==IBus.KEY_space and state&13==4:
            self.finish()
            enabled=not enabled
            self.update_auxiliary_text(IBus.Text.new_from_string('Telex bật' if enabled else 'Telex tắt'),True)
            GLib.timeout_add(900,self.hide_auxiliary_text)
            return True
        if not enabled:return False
        if state & (4|8|64|int(IBus.ModifierType.SUPER_MASK)):
            self.finish()
            return False
        if (65<=key<=90 or 97<=key<=122):
            if len(self.raw)>=48:self.finish()
            self.raw+=chr(key)
        elif self.raw and key==IBus.KEY_BackSpace:self.raw=self.raw[:-1]
        elif self.raw and key==IBus.KEY_Escape:
            self.finish(True)
            return True
        else:
            self.finish()
            return False
        s=typeword(self.raw)
        self.update_preedit_text_with_mode(IBus.Text.new_from_string(s),len(s),bool(s),IBus.PreeditFocusMode.COMMIT)
        return True
bus=IBus.Bus()
factory=None
def activate(*args):
    global factory
    if factory is not None or not bus.is_connected():return
    factory=IBus.Factory.new(bus.get_connection())
    factory.add_engine('govietdeck',Telex.__gtype__)
    comp=IBus.Component.new('org.freedesktop.IBus.GoVietDeck','Telex','2','LicenseRef-proprietary','Go Viet','','','')
    comp.add_engine(IBus.EngineDesc.new('govietdeck','Gõ Việt','Telex','vi','LicenseRef-proprietary','Go Viet','input-keyboard','us'))
    if not bus.register_component(comp):raise RuntimeError('IBus registration failed')
    bus.set_global_engine_async('govietdeck',5000,None,None,None)
def disconnect(*args):
    global factory
    factory=None
bus.connect('connected',activate)
bus.connect('disconnected',disconnect)
activate()
IBus.main()
