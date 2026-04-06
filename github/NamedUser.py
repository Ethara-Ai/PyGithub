############################ Copyrights and license ############################
#                                                                              #
# Copyright 2012 Steve English <steve.english@navetas.com>                     #
# Copyright 2012 Vincent Jacques <vincent@vincent-jacques.net>                 #
# Copyright 2012 Zearin <zearin@gonk.net>                                      #
# Copyright 2013 AKFish <akfish@gmail.com>                                     #
# Copyright 2013 Vincent Jacques <vincent@vincent-jacques.net>                 #
# Copyright 2014 Vincent Jacques <vincent@vincent-jacques.net>                 #
# Copyright 2016 Jannis Gebauer <ja.geb@me.com>                                #
# Copyright 2016 Peter Buckley <dx-pbuckley@users.noreply.github.com>          #
# Copyright 2017 Simon <spam@esemi.ru>                                         #
# Copyright 2018 Bruce Richardson <itsbruce@workshy.org>                       #
# Copyright 2018 Iraquitan Cordeiro Filho <iraquitanfilho@gmail.com>           #
# Copyright 2018 Riccardo Pittau <elfosardo@users.noreply.github.com>          #
# Copyright 2018 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2018 Victor Granic <vmg@boreal321.com>                             #
# Copyright 2018 Wan Liuyang <tsfdye@gmail.com>                                #
# Copyright 2018 namc <namratachaudhary@users.noreply.github.com>              #
# Copyright 2018 sfdye <tsfdye@gmail.com>                                      #
# Copyright 2019 Pavan Kunisetty <nagapavan@users.noreply.github.com>          #
# Copyright 2019 Shibasis Patel <smartshibasish@gmail.com>                     #
# Copyright 2019 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2019 Surya Teja <94suryateja@gmail.com>                            #
# Copyright 2019 Wan Liuyang <tsfdye@gmail.com>                                #
# Copyright 2020 Anuj Bansal <bansalanuj1996@gmail.com>                        #
# Copyright 2020 Daniel Haas <thisisdhaas@gmail.com>                           #
# Copyright 2020 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2021 Mark Walker <mark.walker@realbuzz.com>                        #
# Copyright 2021 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2023 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2023 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2023 Mark Amery <markamery@btinternet.com>                         #
# Copyright 2023 Trim21 <trim21.me@gmail.com>                                  #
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

import urllib.parse
from datetime import datetime
from typing import TYPE_CHECKING, Any

import github.Event
import github.Gist
import github.GithubObject
import github.Organization
import github.PaginatedList
import github.Permissions
import github.Plan
import github.Repository
from github import Consts
from github.GithubObject import Attribute, NotSet, Opt, is_defined, is_undefined
from github.PaginatedList import PaginatedList

if TYPE_CHECKING:
    from github.Event import Event
    from github.Gist import Gist
    from github.Membership import Membership
    from github.Organization import Organization
    from github.Permissions import Permissions
    from github.Plan import Plan
    from github.Project import Project
    from github.Repository import Repository
    from github.UserKey import UserKey


class NamedUser(github.GithubObject.CompletableGithubObject):
    """
    This class represents NamedUsers.

    The reference can be found here
    https://docs.github.com/en/rest/reference/users#get-a-user

    The OpenAPI schema can be found at

    - /components/schemas/actor
    - /components/schemas/collaborator
    - /components/schemas/contributor
    - /components/schemas/nullable-simple-user
    - /components/schemas/private-user
    - /components/schemas/public-user
    - /components/schemas/simple-user

    """

    def _initAttributes(self) -> None:
        pass

    def __eq__(self, other: Any) -> bool:
        return isinstance(other, type(self)) and self.login == other.login and self.id == other.id

    def __hash__(self) -> int:
        return hash((self.id, self.login))

    def __repr__(self) -> str:
        return self.get__repr__({"login": self._login.value})

    @property
    def _identity(self) -> str:
        pass

    @property
    def avatar_url(self) -> str:
        pass

    @property
    def bio(self) -> str | None:
        pass

    @property
    def blog(self) -> str | None:
        pass

    @property
    def business_plus(self) -> bool:
        pass

    @property
    def collaborators(self) -> int | None:
        pass

    @property
    def company(self) -> str | None:
        pass

    @property
    def contributions(self) -> int:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def disk_usage(self) -> int:
        pass

    @property
    def display_login(self) -> str:
        pass

    @property
    def email(self) -> str | None:
        pass

    @property
    def events_url(self) -> str:
        pass

    @property
    def followers(self) -> int:
        pass

    @property
    def followers_url(self) -> str:
        pass

    @property
    def following(self) -> int:
        pass

    @property
    def following_url(self) -> str:
        pass

    @property
    def gists_url(self) -> str:
        pass

    @property
    def gravatar_id(self) -> str | None:
        pass

    @property
    def hireable(self) -> bool | None:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def invitation_teams_url(self) -> str:
        pass

    @property
    def inviter(self) -> NamedUser:
        pass

    @property
    def ldap_dn(self) -> str:
        pass

    @property
    def location(self) -> str | None:
        pass

    @property
    def login(self) -> str:
        pass

    @property
    def name(self) -> str | None:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def notification_email(self) -> str:
        pass

    @property
    def organizations_url(self) -> str:
        pass

    @property
    def owned_private_repos(self) -> int | None:
        pass

    @property
    def permissions(self) -> Permissions:
        pass

    @property
    def plan(self) -> Plan | None:
        pass

    @property
    def private_gists(self) -> int | None:
        pass

    @property
    def public_gists(self) -> int:
        pass

    @property
    def public_repos(self) -> int:
        pass

    @property
    def received_events_url(self) -> str:
        pass

    @property
    def repos_url(self) -> str:
        pass

    @property
    def role(self) -> str:
        pass

    @property
    def role_name(self) -> str:
        pass

    @property
    def site_admin(self) -> bool:
        pass

    @property
    def starred_at(self) -> str:
        pass

    @property
    def starred_url(self) -> str:
        pass

    @property
    def subscriptions_url(self) -> str:
        pass

    @property
    def suspended_at(self) -> datetime | None:
        pass

    @property
    def team_count(self) -> int:
        pass

    @property
    def text_matches(self) -> dict[str, Any]:
        pass

    @property
    def total_private_repos(self) -> int | None:
        pass

    @property
    def twitter_username(self) -> str | None:
        pass

    @property
    def two_factor_authentication(self) -> bool:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def user_view_type(self) -> str:
        pass

    def get_events(self) -> PaginatedList[Event]:
        """
        :calls: `GET /users/{username}/events <https://docs.github.com/en/rest/reference/activity#events>`_
        """
        pass

    def get_followers(self) -> PaginatedList[NamedUser]:
        """
        :calls: `GET /users/{username}/followers <https://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def get_following(self) -> PaginatedList[NamedUser]:
        """
        :calls: `GET /users/{username}/following <https://docs.github.com/en/rest/reference/users#followers>`_
        """
        pass

    def get_gists(self, since: Opt[datetime] = NotSet) -> PaginatedList[Gist]:
        """
        :calls: `GET /users/{username}/gists <https://docs.github.com/en/rest/reference/gists>`_
        """
        pass

    def get_keys(self) -> PaginatedList[UserKey]:
        """
        :calls: `GET /users/{username}/keys <https://docs.github.com/en/rest/reference/users#create-a-public-ssh-key-for-the-authenticated-user>`_
        """
        pass

    def get_orgs(self) -> PaginatedList[Organization]:
        """
        :calls: `GET /users/{username}/orgs <https://docs.github.com/en/rest/reference/orgs>`_
        """
        pass

    def get_projects(self, state: str = "open") -> PaginatedList[Project]:
        """
        :calls: `GET /users/{username}/projects <https://docs.github.com/en/rest/reference/projects#list-user-projects>`_
        """
        pass

    def get_public_events(self) -> PaginatedList[Event]:
        """
        :calls: `GET /users/{username}/events/public <https://docs.github.com/en/rest/reference/activity#events>`_
        """
        pass

    def get_public_received_events(self) -> PaginatedList[Event]:
        """
        :calls: `GET /users/{username}/received_events/public <https://docs.github.com/en/rest/reference/activity#events>`_
        """
        pass

    def get_received_events(self) -> PaginatedList[Event]:
        """
        :calls: `GET /users/{username}/received_events <https://docs.github.com/en/rest/reference/activity#events>`_
        """
        pass

    def get_repo(self, name: str) -> Repository:
        """
        :calls: `GET /repos/{owner}/{repo} <https://docs.github.com/en/rest/reference/repos>`_
        """
        pass

    def get_repos(
        self,
        type: Opt[str] = NotSet,
        sort: Opt[str] = NotSet,
        direction: Opt[str] = NotSet,
    ) -> PaginatedList[Repository]:
        """
        :calls: `GET /users/{username}/repos <https://docs.github.com/en/rest/reference/repos>`_
        """
        pass

    def get_starred(self) -> PaginatedList[Repository]:
        """
        :calls: `GET /users/{username}/starred <https://docs.github.com/en/rest/reference/activity#starring>`_
        """
        pass

    def get_subscriptions(self) -> PaginatedList[Repository]:
        """
        :calls: `GET /users/{username}/subscriptions <https://docs.github.com/en/rest/reference/activity#watching>`_
        """
        pass

    def get_watched(self) -> PaginatedList[Repository]:
        """
        :calls: `GET /users/{username}/watched <https://docs.github.com/en/rest/reference/activity#starring>`_
        """
        pass

    def has_in_following(self, following: NamedUser) -> bool:
        """
        :calls: `GET /users/{username}/following/{target_user} <https://docs.github.com/en/rest/reference/users#check-if-a-user-follows-another-user>`_
        """
        pass

    def get_organization_membership(self, org: str | Organization) -> Membership:
        """
        :calls: `GET /orgs/{org}/memberships/{username} <https://docs.github.com/en/rest/reference/orgs#check-organization-membership-for-a-user>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass


class NamedUserSearchResult(NamedUser):
    """
    This class represents NamedUserSearchResult.

    The reference can be found here
    https://docs.github.com/en/rest/reference/search#search-users

    The OpenAPI schema can be found at

    - /components/schemas/user-search-result-item

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"login": self._login.value, "score": self._score.value})

    @property
    def score(self) -> float:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass


# A better place would be github.OrganizationInvitation.OrganizationInvitation
# but that causes an import cycle. This is a specialization of NamedUser any way.
class OrganizationInvitation(NamedUser):
    """
    This class represents OrganizationInvitation.

    The reference can be found here
    https://docs.github.com/en/rest/orgs/members

    The OpenAPI schema can be found at

    - /components/schemas/organization-invitation

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"id": self._id.value})

    @property
    def failed_at(self) -> str:
        pass

    @property
    def failed_reason(self) -> str:
        pass

    @property
    def invitation_source(self) -> str:
        pass

    def cancel(self) -> bool:
        """
        :calls: `DELETE /orgs/{org}/invitations/{invitation_id} <https://docs.github.com/en/rest/reference/orgs#cancel-an-organization-invitation>`_
        :rtype: bool
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
