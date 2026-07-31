#!/usr/bin/env python
# -*- coding: utf-8 -*-

from Components.ActionMap import ActionMap
from Screens.Screen import Screen
from Screens.HelpMenu import HelpableScreen
from skin import lookupScreen
from renderer import HeaderRenderer

pname = _("Graphical Multi EPG")
pdesc = _("A graphical EPG for all services of an specific bouquet")
pversion = "1.0"
pdate = "20260801"

class CustomMultiEPG(Screen, HelpableScreen):
	EMPTY = 0
	ADD_TIMER = 1
	REMOVE_TIMER = 2
	ENABLE_TIMER = 3
	ZAP = 1
	
	def __init__(self, session, services, zapFunc=None, bouquetChangeCB=None, getbouquetName=None):
		Screen.__init__(self, session)
		HelpableScreen.__init__(self)

		self.services = services
		self.zapFunc = zapFunc
		self.bouquetChangeCB = bouquetChangeCB
		self.bouquetName = getbouquetName
		self["actionMap"] = ActionMap(["SetupActions"],
			{
				"cancel" : self.close
			}, -1)

		self.doAutoZap = False
		self.skinName = "GraphMultiEPG"
		myscreen, path = lookupScreen(self.skinName, 0)

		self.buildHeader()
	
	def buildHeader(self):
		header = HeaderRenderer().asDict()
		for key in header.keys():
			self[key] = header[key]