#!/usr/bin/env python
# -*- coding: utf-8 -*-

from Components.Label import Label


class HeaderRenderer:

    def __init__(self):
        self.title = Label("Header: Title")
        self.name = Label("Header: Name")
        self.progress = 35
        self.startTime = Label("20:15")
        self.endTime = Label("21:45")
        self.startDate = Label("31.07.2026")
        self.extendedTitle = Label("Header: Extended Title")

    def asDict(self):
        return {
            "HeaderTitle": self.title,
            "HeaderName": self.name,
            #"HeaderProgress": self.progress,
            "HeaderStartTime": self.startTime,
            "HeaderEndTime": self.endTime,
            "HeaderStartDate": self.startDate,
            "HeaderExtendedTitle": self.extendedTitle,
        }