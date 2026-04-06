############################ Copyrights and license ############################
#                                                                              #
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

import github.NamedUser
import github.SecretScanAlertInstance
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.SecretScanAlertInstance import SecretScanAlertInstance


class SecretScanAlert(NonCompletableGithubObject):
    """
    This class represents alerts from secret scanning.

    The reference can be found here
    https://docs.github.com/en/rest/reference/secret-scanning.

    The OpenAPI schema can be found at

    - /components/schemas/secret-scanning-alert

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"number": self.number})

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def first_location_detected(self) -> SecretScanAlertInstance:
        pass

    @property
    def has_more_locations(self) -> bool:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def is_base64_encoded(self) -> bool:
        pass

    @property
    def locations_url(self) -> str:
        pass

    @property
    def multi_repo(self) -> bool:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def publicly_leaked(self) -> bool:
        pass

    @property
    def push_protection_bypass_request_comment(self) -> str | None:
        pass

    @property
    def push_protection_bypass_request_html_url(self) -> str | None:
        pass

    @property
    def push_protection_bypass_request_reviewer(self) -> NamedUser | None:
        pass

    @property
    def push_protection_bypass_request_reviewer_comment(self) -> str | None:
        pass

    @property
    def push_protection_bypassed(self) -> bool:
        pass

    @property
    def push_protection_bypassed_at(self) -> datetime | None:
        pass

    @property
    def push_protection_bypassed_by(self) -> NamedUser | None:
        pass

    @property
    def resolution(self) -> str | None:
        pass

    @property
    def resolution_comment(self) -> str | None:
        pass

    @property
    def resolved_at(self) -> datetime | None:
        pass

    @property
    def resolved_by(self) -> NamedUser | None:
        pass

    @property
    def secret(self) -> str:
        pass

    @property
    def secret_type(self) -> str:
        pass

    @property
    def secret_type_display_name(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def validity(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
