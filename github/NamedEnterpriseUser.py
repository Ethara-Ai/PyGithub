############################ Copyrights and license ############################
#                                                                              #
# Copyright 2023 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2023 YugoHino <henom06@gmail.com>                                  #
# Copyright 2024 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2024 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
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

from typing import Any

from github.GithubObject import Attribute, CompletableGithubObject, NotSet


class NamedEnterpriseUser(CompletableGithubObject):
    """
    This class represents NamedEnterpriseUsers.

    The reference can be found here
    https://docs.github.com/en/enterprise-cloud@latest/rest/enterprise-admin/license#list-enterprise-consumed-licenses

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"login": self._github_com_login.value})

    @property
    def enterprise_server_primary_emails(self) -> list:
        pass

    @property
    def enterprise_server_user(self) -> bool:
        pass

    @property
    def enterprise_server_user_ids(self) -> list:
        pass

    @property
    def github_com_enterprise_roles(self) -> list:
        pass

    @property
    def github_com_login(self) -> str:
        pass

    @property
    def github_com_member_roles(self) -> list:
        pass

    @property
    def github_com_name(self) -> str:
        pass

    @property
    def github_com_orgs_with_pending_invites(self) -> list:
        pass

    @property
    def github_com_profile(self) -> str:
        pass

    @property
    def github_com_saml_name_id(self) -> str:
        pass

    @property
    def github_com_two_factor_auth(self) -> bool:
        pass

    @property
    def github_com_user(self) -> bool:
        pass

    @property
    def github_com_verified_domain_emails(self) -> list:
        pass

    @property
    def license_type(self) -> str:
        pass

    @property
    def total_user_accounts(self) -> int:
        pass

    @property
    def visual_studio_license_status(self) -> str:
        pass

    @property
    def visual_studio_subscription_email(self) -> str:
        pass

    @property
    def visual_studio_subscription_user(self) -> bool:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
