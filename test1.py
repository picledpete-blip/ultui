import logging
import threading

if not hasattr(logging, "_acquireLock"):
    _lock = threading.RLock()
    logging._acquireLock = _lock.acquire
    logging._releaseLock = _lock.release
import py_cui

root = py_cui.PyCUI(2,2)
root.set_title("ultui/test1")

text = root.add_label("""
    !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_abcdefghijklmnopqrstuvwxyz{|}~`
""", row=0, column=0, row_span=1, column_span=1)

root.start()