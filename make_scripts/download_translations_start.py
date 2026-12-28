import os
import load_module

pj = os.path.join
pn = os.path.normpath

this_script_path = os.path.dirname(os.path.realpath(__file__))
main_path = pn(this_script_path+"/..")

download_translations_script = load_module.load_module(pn(pj(this_script_path, "download_translations.py")))
download_translations_script.download_translations(main_path, "common", [], False)
