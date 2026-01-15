#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
win = Gtk.Window(title="TEST")
win.set_default_size(400, 300)
win.connect("destroy", Gtk.main_quit)
lbl = Gtk.Label(label="GTK FUNKTIONIERT!")
win.add(lbl)
win.show_all()
Gtk.main()
