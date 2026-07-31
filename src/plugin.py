from Plugins.Plugin import PluginDescriptor
from Screens.ChannelSelection import BouquetSelector, SilentBouquetSelector
from Screens.InfoBar import InfoBar
from Screens import MessageBox
from enigma import eServiceCenter, eServiceReference
from ServiceReference import ServiceReference
from Components.config import config
from skin import loadSkin
from GraphMultiEPG import CustomMultiEPG
import os

Session = None
Servicelist = None

bouquetSel = None
epg_bouquet = None
dlg_stack = [ ]

def zapToService(service):
	if not service is None:
		if Servicelist.getRoot() != epg_bouquet: #already in correct bouquet?
			Servicelist.clearPath()
			if Servicelist.bouquet_root != epg_bouquet:
				Servicelist.enterPath(Servicelist.bouquet_root)
			Servicelist.enterPath(epg_bouquet)
		Servicelist.setCurrentSelection(service) #select the service in Servicelist
		Servicelist.zap()

def getBouquetServices(bouquet):
	services = [ ]
	Servicelist = eServiceCenter.getInstance().list(bouquet)
	if not Servicelist is None:
		while True:
			service = Servicelist.getNext()
			if not service.valid(): #check if end of list
				break
			if service.flags & (eServiceReference.isDirectory | eServiceReference.isMarker): #ignore non playable services
				continue
			services.append(ServiceReference(service))
	return services

def cleanup():
	global Session
	Session = None
	global Servicelist
	Servicelist = None

def closed(ret = None):
	closedScreen = dlg_stack.pop()
	global bouquetSel
	if bouquetSel and closedScreen == bouquetSel:
		bouquetSel = None
	dlgs=len(dlg_stack)
	if ret is None:
		if dlgs > 0: # recursive close wished
			dlg_stack[dlgs-1].close(dlgs > 1)
		if dlgs <= 0:
			if config.usage.multibouquet.value and bouquetSel is not None:
				bouquet = bouquetSel.getCurrent()
			else:
				global Servicelist
				if Servicelist is not None:
					bouquet = Servicelist.getRoot()
			openBouquetEPG(bouquet)
	else:
		if ret and dlgs > 0: # recursive close wished
			dlg_stack[dlgs-1].close(dlgs > 1)
		if dlgs <= 0:
			cleanup()

def openBouquetEPG(bouquet):
	services = getBouquetServices(bouquet)
	bouquetName = getBouquetName()
	if len(services):
		global epg_bouquet
		epg_bouquet = bouquet
		try:
			dlg_stack.append(Session.openWithCallback(closed, CustomMultiEPG, services, zapToService, changeBouquetCB, bouquetName))
		except:
			Session.open(MessageBox, (_("Hier liegt ein Fehler vor!")), MessageBox.TYPE_INFO, timeout=3)
		return True
	return False

def changeBouquetCB(direction, epg):
	if bouquetSel:
		if direction > 0:
			bouquetSel.down()
		else:
			bouquetSel.up()
		bouquet = bouquetSel.getCurrent()
		services = getBouquetServices(bouquet)
		str_name = getBouquetName()
		if len(services):
			global epg_bouquet
			epg_bouquet = bouquet
			epg.setServices(services)
		return(str_name)

def getBouquetName():
	if config.usage.multibouquet.value and bouquetSel is not None:
		bouquet = bouquetSel.getCurrent()
	else:
		global Servicelist
		if Servicelist is not None:
			bouquet = Servicelist.getRoot()
		else:
			return ""
	bname = bouquet.toString()
	str_name = "?"
	ref = "?"
	pos = bname.find(' (TV)') or bname.find(' (Radio)')
	ref = bname[:pos]
	return(ServiceReference(ref).getServiceName())

def openAskBouquet(Session, bouquets, cnt):
	if cnt > 1: # show bouquet list
		global bouquetSel
		try:
			bouquetSel = Session.openWithCallback(closed, BouquetSelector, bouquets, openBouquetEPG, enableWrapAround=True)
		except:
			Session.open(MessageBox, (_("Hier liegt ein Fehler vor!")), MessageBox.TYPE_INFO, timeout=3)
		dlg_stack.append(bouquetSel)
	elif cnt == 1:
		if not openBouquetEPG(bouquets[0][1]):
			cleanup()

def openSilent(Servicelist, bouquets, cnt):
	root = Servicelist.getRoot()
	if cnt > 1: # create bouquet list
		global bouquetSel
		current = 0
		rootstr = root.toCompareString()
		for bouquet in bouquets:
			if bouquet[1].toCompareString() == rootstr:
				break
			current += 1
		if current >= cnt:
			current = 0
		bouquetSel = SilentBouquetSelector(bouquets, True, current)
	if cnt >= 1: # open current bouquet
		if not openBouquetEPG(root):
			cleanup()

def main(session, servicelist = None, **kwargs):
	global Session
	Session = session
	global Servicelist
	if not servicelist and InfoBar and InfoBar.instance:
		servicelist = InfoBar.instance.servicelist
	Servicelist = servicelist
	bouquets = Servicelist.getBouquetList()
	if bouquets is None:
		cnt = 0
	else:
		cnt = len(bouquets)
	if config.usage.multiepg_ask_bouquet.value:
		openAskBouquet(session, bouquets, cnt)
	else:
		openSilent(servicelist, bouquets, cnt)


def loadSkinReal(skinPath):
	if os.path.exists(skinPath):
		loadSkin(skinPath)

def loadPluginSkin(pluginPath):
		loadSkinReal(pluginPath + "skins/skin.xml")

def Plugins(**kwargs):
	loadPluginSkin(kwargs["path"])
	name = _("Graphical Multi EPG")
	descr = _("A graphical EPG for all services of an specific bouquet")
	return [PluginDescriptor(name=name, description=descr, where = PluginDescriptor.WHERE_EVENTINFO, needsRestart = False, fnc=main),
		PluginDescriptor(name=name, description=descr, where = PluginDescriptor.WHERE_EXTENSIONSMENU, needsRestart = False, fnc=main)]
