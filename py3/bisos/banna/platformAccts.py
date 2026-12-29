# -*- coding: utf-8 -*-

""" #+begin_org
* ~[Summary]~ :: =CS-Lib= Platform Accounts (names and roles) Registrar of BANNA (Bisos Assigned Names and Numbers Authority)
#+end_org """

""" #+begin_org
* [[elisp:(org-cycle)][| ~Description~ |]] :: [[file:/bisos/git/auth/bxRepos/blee-binders/bisos-core/PyFwrk/bisos-pip/bisos.cs/_nodeBase_/fullUsagePanel-en.org][BISOS CmndSvcs Panel]]   [[elisp:(org-cycle)][| ]]
The accounts of the platform itself --- bisos and bystar --- by name, with the roles they play.
A capability asks here which accounts a role covers, instead of naming them itself: e.g. the
accounts that get the supplementary groups a capability brings (docker, libvirt, kvm), which
the capability names in its own <name>Info.py and adds in its assemble (bisos.capability
cba_groups). On a site platform the list can grow without touching any capability.
** Names and roles only: their uid and gid are not registered here (Mohsen, 2026-12-29). They
   are bsip's bisosAccounts_lib.sh's, and differ on existing hosts (bystar is 1000 on some).
** The system accounts a capability creates (airflow, kafka, ...) are sysAccts.py's, not these.
** Status: Starting point
#+end_org """

####+BEGIN: b:prog:file/proclamations :outLevel 1
""" #+begin_org
* *[[elisp:(org-cycle)][| Proclamations |]]* :: Libre-Halaal Software --- Part Of BISOS ---  Poly-COMEEGA Format.
** This is Libre-Halaal Software. © Neda Communications, Inc. Subject to AGPL.
** It is part of BISOS (ByStar Internet Services OS)
** Best read and edited  with Blee in Poly-COMEEGA (Polymode Colaborative Org-Mode Enhance Emacs Generalized Authorship)
#+end_org """
####+END:

####+BEGIN: b:prog:file/particulars :authors ("./inserts/authors-mb.org")
""" #+begin_org
* *[[elisp:(org-cycle)][| Particulars |]]* :: This File, Authors, version
** This File: /bisos/git/bxRepos/bisos-pip/banna/py3/bisos/banna/platformAccts.py
** File True Name: /bisos/git/auth/bxRepos/bisos-pip/banna/py3/bisos/banna/platformAccts.py
** Authors: Mohsen BANAN, http://mohsen.banan.1.byname.net/contact
#+end_org """
####+END:

from dataclasses import dataclass


####+BEGIN: blee:bxPanel:foldingSection :outLevel 0 :sep nil :title "Data Classes " :anchor ""  :extraInfo "Data Class Definitions"
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*     [[elisp:(outline-show-subtree+toggle)][| _Data Classes _: |]]  Data Class Definitions  [[elisp:(org-shifttab)][<)]] E|
#+end_org """
####+END:

####+BEGIN: b:py3:class/decl :className "PlatformAcctInfo" :superClass "object" :classType "basic" :deco "@dataclass" :comment "Abstraction of a Platform Account"
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*  Cls-basic  [[elisp:(outline-show-subtree+toggle)][||]] /PlatformAcctInfo/  superClass=object =Abstraction of a Platform Account=  [[elisp:(org-cycle)][| ]]
#+end_org """
@dataclass
class PlatformAcctInfo(object):
####+END:
    """
** A platform account by name, and the roles it plays (capabilityGroupsRole, ...).
"""
    acctName: str
    roles: tuple[str, ...] = ()
    acctDescription: str | None = None
    assignedBy: str | None = None
    assignmentDate: str | None = None


# The role of the accounts that get the supplementary groups a capability brings.
capabilityGroupsRole = "capabilityGroups"

bisos = PlatformAcctInfo(
    acctName='bisos',
    roles=(capabilityGroupsRole,),
    acctDescription="The BISOS platform account: owns /bisos; builds the base container images",
    assignedBy="Mohsen",
    assignmentDate="<2026-12-29 Tue>",
)

bystar = PlatformAcctInfo(
    acctName='bystar',
    roles=(capabilityGroupsRole,),
    acctDescription="The platform's usage account: the developer's desktop and shells",
    assignedBy="Mohsen",
    assignmentDate="<2026-12-29 Tue>",
)

platformAcctsList = [bisos, bystar]


####+BEGIN: blee:bxPanel:foldingSection :outLevel 0 :sep nil :title "Functions" :anchor ""  :extraInfo "Lookups"
""" #+begin_org
*  _[[elisp:(blee:menu-sel:outline:popupMenu)][±]]_ _[[elisp:(blee:menu-sel:navigation:popupMenu)][Ξ]]_ [[elisp:(outline-show-branches+toggle)][|=]] [[elisp:(bx:orgm:indirectBufOther)][|>]] *[[elisp:(blee:ppmm:org-mode-toggle)][|N]]*     [[elisp:(outline-show-subtree+toggle)][| _Functions_: |]]  Lookups  [[elisp:(org-shifttab)][<)]] E|
#+end_org """
####+END:

def platformAcctOf(acctName: str) -> PlatformAcctInfo:
    """The registered platform account named acctName; KeyError when there is none."""
    for each in platformAcctsList:
        if each.acctName == acctName:
            return each
    raise KeyError(f"no platform account named {acctName!r} in bisos.banna.platformAccts")


def acctsWithRole(role: str) -> list[str]:
    """The names of the platform accounts that play role, in registry order."""
    return [each.acctName for each in platformAcctsList if role in each.roles]


def capabilityGroupsAccts() -> list[str]:
    """The accounts that get the supplementary groups a capability brings: bisos and bystar."""
    return acctsWithRole(capabilityGroupsRole)


####+BEGIN: b:py3:cs:framework/endOfFile :basedOn "classification"
""" #+begin_org
* [[elisp:(org-cycle)][| *End-Of-Editable-Text* |]] :: emacs and org variables and control parameters
#+end_org """

#+STARTUP: showall

### local variables:
### no-byte-compile: t
### end:
####+END:
