# -*- coding: utf-8 -*-
""" #+begin_org
* *[[elisp:(org-cycle)][| Particulars |]]* :: Dispense audio and video (placeholder)
** This File: /bisos/git/bxRepos/bisos-pip/av/py3/bisos/av/avDispense_csu.py
** Authors: Mohsen BANAN, http://mohsen.banan.1.byname.net/contact
#+end_org """

####+BEGIN: b:py3:cs:file/dblockControls :classification "cs-u"
""" #+begin_org
* [[elisp:(org-cycle)][| /Control Parameters Of This File/ |]] :: dblk ctrls classifications=cs-u
#+BEGIN_SRC emacs-lisp
(setq-local b:dblockControls t) ; (setq-local b:dblockControls nil)
(put 'b:dblockControls 'py3:cs:Classification "cs-u") ; one of cs-mu, cs-u, cs-lib, bpf-lib, pyLibPure
#+END_SRC
#+RESULTS:
: cs-u
#+end_org """
####+END:

####+BEGIN: b:py3:file/particulars-csInfo :status "inUse"
""" #+begin_org
* *[[elisp:(org-cycle)][| Particulars-csInfo |]]*
#+end_org """
if 'csInfo' not in globals(): import typing ; csInfo: typing.Dict[str, typing.Any] = { 'moduleName': ['loadAs'], }
csInfo['version'] = '202612210001'
csInfo['status']  = 'inDev'
csInfo['panel'] = 'avDispense_csu-Panel.org'
csInfo['groupingType'] = 'IcmGroupingType-pkged'
csInfo['cmndParts'] = 'IcmCmndParts[common] IcmCmndParts[param]'
####+END:

""" #+begin_org
* [[elisp:(org-cycle)][| ~Description~ |]] :: Audio and video dispensing
Placeholder: recording, processing, disposition, streaming and delivery of audio and video will be
added here. For now it only describes bisos.av and what av-sbom.pcs installs.
** Status: Placeholder, in development
** /[[elisp:(org-cycle)][| Planned Improvements |]]/ :
#+end_org """

####+BEGIN: b:py3:cs:framework/imports :basedOn "classification"
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  CsFrmWrk   [[elisp:(outline-show-subtree+toggle)][||]] *Imports* =Based on Classification=cs-u=
#+end_org """
from bisos import b  # noqa: E402
from bisos.b import cs
from bisos.b import b_io
import collections
####+END:

import pathlib
import shutil
import typing

from bisos.csSeed import seedsLib
from bisos.av import avDispense_seedInfo as seedInfo

# The programs the av-sbom.pcs packages install: (program, apt package)
programs = (
    ("vlc", "vlc"), ("mpv", "mpv"),
    ("pdfpc", "pdf-presenter-console"), ("impressive", "impressive"), ("evince", "evince"), ("okular", "okular"),
    ("feh", "feh"),
)

####+BEGIN: b:py3:cs:orgItem/section :title "Common Parameters Specification" :comment "based on cs.param.CmndParamDict -- As expected from CSU-s"
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  /Section/    [[elisp:(outline-show-subtree+toggle)][||]] *Common Parameters Specification* based on cs.param.CmndParamDict -- As expected from CSU-s  [[elisp:(org-cycle)][| ]]
#+end_org """
####+END:

####+BEGIN: b:py3:cs:func/typing :funcName "commonParamsSpecify" :comment "~CSU Specification~" :funcType "ParSpc" :deco ""
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  F-T-ParSpc [[elisp:(outline-show-subtree+toggle)][||]] /commonParamsSpecify/  ~CSU Specification~  [[elisp:(org-cycle)][| ]]
#+end_org """
def commonParamsSpecify(
####+END:
        csParams: cs.param.CmndParamDict,
) -> None:
    pass

####+BEGIN: b:py3:cs:orgItem/section :title "CmndSvcs" :comment "Command Services"
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  /Section/    [[elisp:(outline-show-subtree+toggle)][||]] *CmndSvcs* Command Services  [[elisp:(org-cycle)][| ]]
#+end_org """
####+END:

####+BEGIN: b:py3:cs:cmnd/classHead :cmndName "avStatus" :comment "Which of bisos.av's programs are on PATH" :parsMand "" :parsOpt "" :argsMin 0 :argsMax 0 :pyInv ""
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  CmndSvc-   [[elisp:(outline-show-subtree+toggle)][||]] <<avStatus>>  *Which of bisos.av's programs are on PATH*  =verify= ro=cli   [[elisp:(org-cycle)][| ]]
#+end_org """
class avStatus(cs.Cmnd):
    cmndParamsMandatory = [ ]
    cmndParamsOptional = [ ]
    cmndArgsLen = {'Min': 0, 'Max': 0,}

    @cs.track(fnLoc=True, fnEntry=True, fnExit=True)
    def cmnd(self,
             rtInv: cs.RtInvoker,
             cmndOutcome: b.op.Outcome,
    ) -> b.op.Outcome:
        """Which of bisos.av's programs are on PATH"""
        failed = b_io.eh.badOutcome
        callParamsDict = {}
        if self.invocationValidate(rtInv, cmndOutcome, callParamsDict, None).isProblematic():
            return failed(cmndOutcome)
####+END:
        for prog, aptPkg in programs:
            where = shutil.which(prog)
            print(f"{prog:12} {where if where else 'missing'}  (apt: {aptPkg})")

        return cmndOutcome.set(
            opError=b.op.OpError.Success,
            opResults=None,
        )


####+BEGIN: b:py3:cs:cmnd/classHead :cmndName "nicheMe" :extent "verify" :ro "cli" :comment "Plant avDispense.ncs, a niche of avDispense-seed.cs" :parsMand "" :parsOpt "" :argsMin 0 :argsMax 1 :pyInv ""
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  CmndSvc-   [[elisp:(outline-show-subtree+toggle)][||]] <<nicheMe>>  *Plant avDispense.ncs, a niche of avDispense-seed.cs*  =verify= argsMin=0 argsMax=1 ro=cli   [[elisp:(org-cycle)][| ]]
#+end_org """
class nicheMe(cs.Cmnd):
    cmndParamsMandatory = [ ]
    cmndParamsOptional = [ ]
    cmndArgsLen = {'Min': 0, 'Max': 1,}

    @cs.track(fnLoc=True, fnEntry=True, fnExit=True)
    def cmnd(self,
             rtInv: cs.RtInvoker,
             cmndOutcome: b.op.Outcome,
             argsList: typing.Optional[list[str]]=None,  # CsArgs
    ) -> b.op.Outcome:
        """Plant avDispense.ncs, a niche of avDispense-seed.cs"""
        failed = b_io.eh.badOutcome
        callParamsDict = {}
        if self.invocationValidate(rtInv, cmndOutcome, callParamsDict, argsList).isProblematic():
            return failed(cmndOutcome)
        cmndArgsSpecDict = self.cmndArgsSpec()
####+END:
        self.cmndDocStr(f""" #+begin_org
** [[elisp:(org-cycle)][| *CmndDesc:* | ]]  nicheMe [<dir>]: <dir> (default: the current directory) gets avDispense.ncs, naming its PDF (presentation.pdf, else the one PDF there) and the seconds a page shows. Edit them; running ./avDispense.ncs then shows the examples menu for them. A file already there is left alone.
        #+end_org """)
        directory = pathlib.Path(argsList[0] if argsList else ".").absolute()
        if not directory.is_dir():
            b_io.eh.problem_usageError(f"{directory} is not a directory")
            return failed(cmndOutcome)
        target = directory / seedInfo.ncsName
        if target.exists():
            print(f"{target} -- in place")
        else:
            target.write_text(seedInfo.ncsTemplate(seedInfo.pdfFileGuess(directory), seedInfo.defaultPageSeconds))
            target.chmod(0o775)
            print(f"{target} -- planted")
        return cmndOutcome.set(opError=b.OpError.Success, opResults=None)


def examples_csu() -> b.op.Outcome:
    """Common Usage Examples for this Command-Service Unit"""

    cmnd = cs.examples.cmndEnter
    literal = cs.examples.execInsert

    cmndOutcome = b.op.Outcome()

    planted = seedsLib.seededCsxuInfo.plantOfThisSeed is not None
    info = seedInfo.avDispenseSeedInfo
    pageSeconds = info.pageSeconds if info.pageSeconds is not None else seedInfo.defaultPageSeconds

    if planted:
        cs.examples.menuChapter(f'*Niche* -- {pathlib.Path(seedsLib.seededCsxuInfo.plantOfThisSeed).name}: '
                                f'pdfFile={info.pdfFile} pageSeconds={pageSeconds}')

    cs.examples.menuChapter('*Status*')
    cmnd('avStatus', comment=" # the dispensing programs: present or missing")
    cmnd('nicheMe', comment=" # plant avDispense.ncs here: this directory's PDF and seconds a page")

    cs.examples.menuChapter('*Software Bill Of Materials*')
    literal("av-sbom.pcs -i aptPkgs_list")
    literal("av-sbom.pcs -i sbom_fullUpdate")

    # The niche's pdfFile, else presentation.pdf of the current directory when there is one, else a placeholder to edit
    warning = ""
    if info.pdfFile is not None:
        pdf = info.pdfFile
        if not pathlib.Path(pdf).is_file():
            warning = f"  WARNING: {pdf} is not in {pathlib.Path.cwd()}"
    else:
        pdf = seedInfo.defaultPdfFile if pathlib.Path(seedInfo.defaultPdfFile).is_file() else "<file.pdf>"

    cs.examples.menuChapter(f'*PDF Dispensers* -- {pdf}{warning}')
    # impressive is a Python script (#!/usr/bin/env python3) that needs the system's pygame: the BISOS venv's
    # python3, first on PATH, lacks it. -W ignore silences impressive's invalid-escape SyntaxWarnings.
    impressive = "/usr/bin/python3 -W ignore /usr/bin/impressive"
    literal(f"{impressive} {pdf}")
    literal(f"{impressive} -a {pageSeconds} -w {pdf}   # {pageSeconds} seconds a page, wrap around to the first page")
    literal(f"pdfpc {pdf}")
    literal(f"pdfpc -d 30 {pdf}   # a 30 minute timer")
    literal(f"pdfpc -s {pdf}   # swap the presentation and presenter screens")
    literal(f"evince {pdf}")
    literal(f"okular {pdf}")

    cs.examples.menuChapter('*Image Dispensers*')
    literal("feh -F -Z -D 5 .   # slideshow of this directory, 5 seconds an image, fullscreen, loops")
    literal("feh -F -Z -D 5 -r <dir>   # recursive")
    literal("feh -F -Z -D 5 -z <dir>   # randomized")
    literal("feh <file.jpg>")

    # A playlist is a .m3u/.xspf/.pls file (m3u: one path per line, ls <dir>/*.mp4 > playlist.m3u), or a directory.
    # It can hold video as well as audio.
    cs.examples.menuChapter('*Audio Dispensers* -- mpv')
    literal("mpv --no-video <file.mp3>")
    literal("mpv --no-video <dir>   # a directory as a playlist")
    literal("mpv --no-video --playlist=<playlist.m3u>")
    literal("mpv --no-video --loop-playlist=inf --playlist=<playlist.m3u>   # loop the playlist forever")
    literal("mpv --no-video --loop-playlist=inf --shuffle --playlist=<playlist.m3u>   # loop, shuffled")
    literal("mpv --no-video --loop-file=inf <file.mp3>   # repeat one file")

    cs.examples.menuChapter('*Audio Dispensers* -- vlc')
    literal("vlc <file.mp3>")
    literal("vlc <dir>   # a directory as a playlist")
    literal("vlc --no-video <playlist.m3u>")
    literal("vlc --no-video -L <playlist.m3u>   # loop the playlist (--loop: repeat all)")
    literal("vlc --no-video -L -Z <playlist.m3u>   # loop, shuffled (--random)")
    literal("vlc --no-video -R <file.mp3>   # repeat one file (--repeat)")

    cs.examples.menuChapter('*Video Dispensers* -- mpv')
    literal("mpv --fs <file.mp4>")
    literal("mpv --fs <dir>   # a directory as a playlist")
    literal("mpv --fs --playlist=<playlist.m3u>   # a video playlist")
    literal("mpv --fs --loop-playlist=inf --playlist=<playlist.m3u>   # loop the playlist forever")
    literal("mpv --fs --loop-playlist=inf --shuffle --playlist=<playlist.m3u>   # loop, shuffled")
    literal("mpv --fs --loop-file=inf <file.mp4>   # repeat one file")

    cs.examples.menuChapter('*Video Dispensers* -- vlc')
    literal("vlc --fullscreen <file.mp4>")
    literal("vlc --fullscreen <dir>   # a directory as a playlist")
    literal("vlc --fullscreen <playlist.m3u>   # a video playlist")
    literal("vlc --fullscreen -L <playlist.m3u>   # loop the playlist (--loop: repeat all)")
    literal("vlc --fullscreen -L -Z <playlist.m3u>   # loop, shuffled (--random)")
    literal("vlc --fullscreen -R <file.mp4>   # repeat one file (--repeat)")

    cs.examples.menuChapter('*End-Of Examples*')
    return cmndOutcome
