#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import psutil

win = Gtk.Window(title="HardMon MINI")
win.set_default_size(600, 400)
win.connect("destroy", Gtk.main_quit)

box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
box.set_margin_top(20)
box.set_margin_bottom(20)
box.set_margin_start(20)
box.set_margin_end(20)
win.add(box)

cpu_lbl = Gtk.Label(label="CPU: Loading...")
ram_lbl = Gtk.Label(label="RAM: Loading...")
box.pack_start(cpu_lbl, False, False, 5)
box.pack_start(ram_lbl, False, False, 5)

def update():
    cpu = psutil.cpu_percent()
    mem
