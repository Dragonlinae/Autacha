import ahk
ahk_inst = ahk.AHK(version='v2')

def key(win, key):
  if win is not None:
    win.send(key)
  else:
    ahk_inst.send(key)

def exec_keyboard(win, keyboard_event):
  if keyboard_event["repeat"] == 0:
    return
  keyboard_event["repeat"] -= 1
  key(win, keyboard_event["key"])
