import logging
import threading

if not hasattr(logging, "_acquireLock"):
    _lock = threading.RLock()
    logging._acquireLock = _lock.acquire
    logging._releaseLock = _lock.release
import py_cui
import subprocess
import sys

def callmodule():
    m = select.get()
    root.stop()
    result = subprocess.run([sys.executable, modules[m]])
    if result.returncode != 0:
        print("error: ", result.stderr)
        input()
    root.start
modules = {
    "test1" : "test1.py",
    "map" : "map.py"
}


root = py_cui.PyCUI(4,2)
root.set_title("ultui")

select = root.add_scroll_menu("Modules", row=0,column=1,column_span=1,row_span=3)
select.add_item_list(list(modules))
select.add_key_command(py_cui.keys.KEY_ENTER, callmodule)

root.start()