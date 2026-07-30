#!/usr/bin/env python
# -*- coding: utf-8 -*-

from Components.Screes import Screens

import os
import skin

pname = _("Graphical Multi EPG")
pdesc = _("A graphical EPG for all services of an specific bouquet")
pversion = "1.8-r5"
pdate = "20200801"

class CustomMultiEPG(Screen, HelpableScreen):
	EMPTY = 0
	ADD_TIMER = 1
	REMOVE_TIMER = 2
	ENABLE_TIMER = 3
	ZAP = 1
	
	def __init__(self, session, services, zapFunc=None, bouquetChangeCB=None, getbouquetName=None):
		Screen.__init__(self, session)
		if not AutoTimerHook.CHECKAUTOTIMER:
			AutoTimerHook.initAutoTimerGlobals()
		HelpableScreen.__init__(self)

		if config.misc.graph_mepg_skin.value == "SKIN0":
			self.skinName = "GraphMultiEPG"
		
		self.doAutoZap = False
		myscreen, path = lookupScreen(self.skinName, 0)
		for element in myscreen:
			# Render
		
        cur_ref = NavigationInstance.instance.getCurrentlyPlayingServiceReference()
		if cur_ref.getPath():
			self.doAutoZap = False
		
		now = time()
		
        self["key_red"] = Button("")
		self["key_green"] = Button("")
