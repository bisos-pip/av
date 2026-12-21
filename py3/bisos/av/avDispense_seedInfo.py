# -*- coding: utf-8 -*-
""" #+begin_org
* ~[Summary]~ :: What an avDispense.ncs (a niche of avDispense-seed.cs) says: the target PDF and the seconds a page shows.
A niche customizes the arguments and parameters of the examples menu; the commands are the seed's.
#+end_org """
if 'csInfo' not in globals(): import typing ; csInfo: typing.Dict[str, typing.Any] = { 'moduleName': ['loadAs'], }
csInfo['version'] = '202612210002'
csInfo['status']  = 'inDev'

import dataclasses
import pathlib
import typing

ncsName = "avDispense.ncs"

defaultPdfFile = "presentation.pdf"
defaultPageSeconds = 10


@dataclasses.dataclass
class AvDispenseSeedInfo:
    """ The singleton an avDispense.ncs fills with setup(). """
    pdfFile: typing.Optional[str] = None        # the PDF to dispense; None: presentation.pdf when it is there
    pageSeconds: typing.Optional[int] = None    # seconds a page shows (impressive -a); None: defaultPageSeconds

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


avDispenseSeedInfo = AvDispenseSeedInfo()


def setup(
        pdfFile: typing.Optional[str] = None,
        pageSeconds: typing.Optional[int] = None,
) -> None:
    avDispenseSeedInfo.pdfFile = pdfFile
    avDispenseSeedInfo.pageSeconds = pageSeconds


def pdfFileGuess(directory: pathlib.Path) -> str:
    """ What a new niche in directory names: presentation.pdf, else the one PDF that is there, else presentation.pdf. """
    if (directory / defaultPdfFile).is_file():
        return defaultPdfFile
    found = sorted(each.name for each in directory.glob("*.pdf") if each.is_file())
    return found[0] if len(found) == 1 else defaultPdfFile


def ncsTemplate(pdfFile: str, pageSeconds: int) -> str:
    return f'''#!/usr/bin/env python
""" #+begin_org
* {ncsName} --- a niche of avDispense-seed.cs for this directory: running it shows the avDispense examples
* menu for the PDF below, a page at a time for pageSeconds. Edit the two values.
#+end_org """
from bisos.av import avDispense_seed  # noqa: F401  _atExit_
from bisos.av import avDispense_seedInfo
avDispense_seedInfo.setup(
    pdfFile="{pdfFile}",
    pageSeconds={pageSeconds},
)
'''
