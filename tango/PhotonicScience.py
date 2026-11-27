############################################################################
# This file is part of LImA, a Library for Image Acquisition
#
# Copyright (C) : 2009-2011
# European Synchrotron Radiation Facility
# BP 220, Grenoble 38043
# FRANCE
#
# This is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This software is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, see <http://www.gnu.org/licenses/>.
############################################################################
#=============================================================================
#
# file :        PhotonicScience.py
#
# description : Python source for the Roper Scientific and its commands.
#                The class is derived from Device. It represents the
#                CORBA servant object which will be accessed from the
#                network. All commands which can be executed on the
#                Pilatus are implemented in this file.
#
# project :     TANGO Device Server
#
# copyleft :    European Synchrotron Radiation Facility
#               BP 220, Grenoble 38043
#               FRANCE
#
#=============================================================================
#         (c) - Bliss - ESRF
#=============================================================================
#
from tango import DevState
from tango.server import Device, command, device_property
from lima import core
from Lima import PhotonicScience as PhotonicScienceAcq
from lima.server import AttrHelper


class PhotonicScience(Device):

    core.DEB_CLASS(core.DebModule.DebModApplication, 'LimaCCDs')

    camera_library_path = device_property(dtype=str, default_value="")

#------------------------------------------------------------------
#    Device initialization
#------------------------------------------------------------------
    @core.DEB_MEMBER_FUNCT
    def init_device(self):
        Device.init_device(self)
        self.set_state(DevState.ON)

    @command(dtype_in=str, dtype_out=(str,))
    @core.DEB_MEMBER_FUNCT
    def getAttrStringValueList(self, attr_name):
        return AttrHelper.get_attr_string_value_list(self, attr_name)

#----------------------------------------------------------------------------
# Plugins
#----------------------------------------------------------------------------
_PhotonicScienceCam = None
_PhotonicScienceInterface = None

def get_control(camera_library_path = "",**keys) :
    global _PhotonicScienceCam
    global _PhotonicScienceInterface
    if _PhotonicScienceCam is None:
        _PhotonicScienceCam = PhotonicScienceAcq.Camera(camera_library_path)
        _PhotonicScienceInterface = PhotonicScienceAcq.Interface(_PhotonicScienceCam)
    return core.CtControl(_PhotonicScienceInterface)

def get_tango_specific_class_n_device():
    return PhotonicScience.TangoClassClass, PhotonicScience
