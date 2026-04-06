############################ Copyrights and license ############################
#                                                                              #
# Copyright 2025 Bill Napier <napier@pobox.com>                                #
# Copyright 2025 Enrico Minack <github@enrico.minack.dev>                      #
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
from typing import Any

from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet


class CodeSecurityConfig(NonCompletableGithubObject):
    """
    This class represents Configurations for Code Security.

    The reference can be found here
    https://docs.github.com/en/rest/code-security/configurations.

    The OpenAPI schema can be found at

    - /components/schemas/code-security-configuration

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__(
            {
                "id": self.id,
                "name": self.name,
                "description": self.description,
            }
        )

    @property
    def advanced_security(self) -> str:
        pass

    @property
    def code_scanning_default_setup(self) -> str:
        pass

    @property
    def code_scanning_delegated_alert_dismissal(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def dependabot_alerts(self) -> str:
        pass

    @property
    def dependabot_security_updates(self) -> str:
        pass

    @property
    def dependency_graph(self) -> str:
        pass

    @property
    def dependency_graph_autosubmit_action(self) -> str:
        pass

    @property
    def dependency_graph_autosubmit_action_options(self) -> dict[str, Any]:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def enforcement(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def private_vulnerability_reporting(self) -> str:
        pass

    @property
    def secret_scanning(self) -> str:
        pass

    @property
    def secret_scanning_delegated_alert_dismissal(self) -> str:
        pass

    @property
    def secret_scanning_delegated_bypass(self) -> str:
        pass

    @property
    def secret_scanning_delegated_bypass_options(self) -> dict[str, Any]:
        pass

    @property
    def secret_scanning_generic_secrets(self) -> str:
        pass

    @property
    def secret_scanning_non_provider_patterns(self) -> str:
        pass

    @property
    def secret_scanning_push_protection(self) -> str:
        pass

    @property
    def secret_scanning_validity_checks(self) -> str:
        pass

    @property
    def target_type(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
