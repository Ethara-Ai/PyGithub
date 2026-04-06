############################ Copyrights and license ############################
#                                                                              #
# Copyright 2022 Eric Nieuwland <eric.nieuwland@gmail.com>                     #
# Copyright 2023 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2023 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2023 Trim21 <trim21.me@gmail.com>                                  #
# Copyright 2024 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2024 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2025 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2025 ReenigneArcher <42013603+ReenigneArcher@users.noreply.github.com>#
# Copyright 2026 Matt Davis <35502728+matt-davis27@users.noreply.github.com>   #
#                                                                              #
# This file is part of PyGithub.                                               #
# http://pygithub.readthedocs.io/                                              #
#                                                                              #
# PyGithub is free software: you can redistribute it and/or modify it under    #
# the terms of the GNU Lesser General Public License as published by the Free  #
# Software Foundation, either version 3 of the License, or (at your option)    #
# any later version.                                                           #
#                                                                              #
# PyGithub is distributed in the hope that it will be useful, but WITHOUT ANY  #
# WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS    #
# FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more #
# details.                                                                     #
#                                                                              #
# You should have received a copy of the GNU Lesser General Public License     #
# along with PyGithub. If not, see <http://www.gnu.org/licenses/>.             #
#                                                                              #
################################################################################

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING, Any

import github.CodeScanAlertInstance
import github.CodeScanRule
import github.CodeScanTool
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
from github.PaginatedList import PaginatedList

if TYPE_CHECKING:
    from github.CodeScanAlertInstance import CodeScanAlertInstance
    from github.CodeScanRule import CodeScanRule
    from github.CodeScanTool import CodeScanTool
    from github.NamedUser import NamedUser
    from github.Organization import Organization


class CodeScanAlert(NonCompletableGithubObject):
    """
    This class represents alerts from code scanning.

    The reference can be found here
    https://docs.github.com/en/rest/reference/code-scanning.

    The OpenAPI schema can be found at

    - /components/schemas/code-scanning-alert
    - /components/schemas/code-scanning-alert-items

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"number": self.number, "id": self.rule.id})

    @property
    def assignees(self) -> list[NamedUser]:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def dismissal_approved_by(self) -> NamedUser | Organization:
        pass

    @property
    def dismissed_at(self) -> datetime | None:
        pass

    @property
    def dismissed_by(self) -> NamedUser | None:
        pass

    @property
    def dismissed_comment(self) -> str | None:
        pass

    @property
    def dismissed_reason(self) -> str | None:
        pass

    @property
    def fixed_at(self) -> datetime | None:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def instances_url(self) -> str:
        pass

    @property
    def most_recent_instance(self) -> CodeScanAlertInstance:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def rule(self) -> CodeScanRule:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def tool(self) -> CodeScanTool:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def get_instances(self) -> PaginatedList[CodeScanAlertInstance]:
        """
        :calls: `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/instances <https://docs.github.com/en/rest/code-scanning/code-scanning#list-instances-of-a-code-scanning-alert>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
