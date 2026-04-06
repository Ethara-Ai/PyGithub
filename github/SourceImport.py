############################ Copyrights and license ############################
#                                                                              #
# Copyright 2018 Hayden Fuss <wifu1234@gmail.com>                              #
# Copyright 2018 Wan Liuyang <tsfdye@gmail.com>                                #
# Copyright 2019 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2019 Wan Liuyang <tsfdye@gmail.com>                                #
# Copyright 2020 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2021 Mark Walker <mark.walker@realbuzz.com>                        #
# Copyright 2021 Steve Kowalik <steven@wedontsleep.org>                        #
# Copyright 2023 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2023 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2023 Trim21 <trim21.me@gmail.com>                                  #
# Copyright 2024 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2024 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2025 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2026 Enrico Minack <github@enrico.minack.dev>                      #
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

from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet


class SourceImport(CompletableGithubObject):
    """
    This class represents SourceImports.

    The reference can be found here
    https://docs.github.com/en/rest/reference/migrations#source-imports

    The OpenAPI schema can be found at

    - /components/schemas/import

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__(
            {
                "vcs_url": self._vcs_url.value,
                "repository_url": self._repository_url.value,
                "status": self._status.value,
                "url": self._url.value,
            }
        )

    @property
    def authors_count(self) -> int:
        pass

    @property
    def authors_url(self) -> str:
        pass

    @property
    def commit_count(self) -> int:
        pass

    @property
    def error_message(self) -> str:
        pass

    @property
    def failed_step(self) -> str:
        pass

    @property
    def has_large_files(self) -> bool:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def import_percent(self) -> int:
        pass

    @property
    def large_files_count(self) -> int:
        pass

    @property
    def large_files_size(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def project_choices(self) -> list[dict[str, Any]]:
        pass

    @property
    def push_percent(self) -> int:
        pass

    @property
    def repository_url(self) -> str:
        pass

    @property
    def status(self) -> str:
        pass

    @property
    def status_text(self) -> str:
        pass

    @property
    def svc_root(self) -> str:
        pass

    @property
    def svn_root(self) -> str:
        pass

    @property
    def tfvc_project(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def use_lfs(self) -> str:
        pass

    @property
    def vcs(self) -> str:
        pass

    @property
    def vcs_url(self) -> str:
        pass

    def update(
        self, additional_headers: dict[str, Any] | None = None, parameters: dict[str, Any] | None = None
    ) -> bool:
        import_header = {"Accept": Consts.mediaTypeImportPreview}
        return super().update(additional_headers=import_header, parameters=parameters)

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
