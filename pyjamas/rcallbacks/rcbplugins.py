"""
    PyJAMAS is Just A More Awesome Siesta
    Copyright (C) 2018  Rodrigo Fernandez-Gonzalez (rodrigo.fernandez.gonzalez@utoronto.ca)

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import importlib
import os
import sys

from PyQt5 import QtWidgets

import pyjamas.pjscore as pjscore
from pyjamas.rcallbacks.rcallback import RCallback

class RCBPlugins(RCallback):
    def cbInstallPlugin(self, filename: str = None):  # Handle IO errors
        # Get file name.
        if filename is None or filename is False or filename == '': # When the menu option is clicked on, for some reason that I do not understand, the function is called with filename = False, which causes a bunch of problems.
            fname = QtWidgets.QFileDialog.getOpenFileName(None, 'Install plugin ...', self.pjs.cwd,
                                                          filter='PyJAMAS plugin (*' + pjscore.PyJAMAS.plugin_extension + ')')  # fname[0] is the full filename, fname[1] is the filter used.
            filename = fname[0]
            if filename == '':
                return False

        self.install_plugin(filename)

        return True

    def cbRemovePlugin(self, filename: str):
        pass


    def install_plugin(self, plugin_path: str) -> bool:
        path, name = os.path.split(plugin_path)
        modulename, ext = os.path.splitext(name)
        os.chdir(path)
        sys.path.append(path)

        #from modulename import PJSPlugin # or some other class name that extends PJSPluginABC.
        PJSPlugin = importlib.import_module(modulename)
        plugin = PJSPlugin.PJSPlugin(self.pjs)
        self.pjs.plugin_list.append(plugin)

        # How does one find the name of the class stored in a file?
        # clsname = inspect.getmembers(sys.modules[__name__], inspect.isclass)

        # Copy plugin to plugins folder (which should be in sys.path. Remove path from sys.path.
        print("Copy plugin to plugins folder.")

        self.pjs.addMenuItem(self.pjs.menuPlugins, plugin.name(), None, plugin.run)

        os.chdir(self.pjs.cwd)

        return True
