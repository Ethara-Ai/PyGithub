############################ Copyrights and license ############################
#                                                                              #
# Copyright 2023 Enrico Minack <github@enrico.minack.dev>                      #
# Copyright 2023 Jirka Borovec <6035284+Borda@users.noreply.github.com>        #
# Copyright 2023 Jonathan Greg <31892308+jmgreg31@users.noreply.github.com>    #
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

from datetime import datetime
from typing import Any

from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet


class HookDeliverySummary(NonCompletableGithubObject):
    """
    This class represents a Summary of HookDeliveries.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery-item

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"id": self._id.value})

    @property
    def action(self) -> str | None:
        pass

    @property
    def delivered_at(self) -> datetime | None:
        pass

    @property
    def duration(self) -> float | None:
        pass

    @property
    def event(self) -> str | None:
        pass

    @property
    def guid(self) -> str | None:
        pass

    @property
    def id(self) -> int | None:
        pass

    @property
    def installation_id(self) -> int | None:
        pass

    @property
    def redelivery(self) -> bool | None:
        pass

    @property
    def repository_id(self) -> int | None:
        pass

    @property
    def status(self) -> str | None:
        pass

    @property
    def status_code(self) -> int | None:
        pass

    @property
    def throttled_at(self) -> datetime:
        pass

    @property
    def url(self) -> str | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass


class HookDeliveryRequest(NonCompletableGithubObject):
    """
    This class represents a HookDeliveryRequest.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery/properties/request

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"payload": self._payload.value})

    @property
    def headers(self) -> dict | None:
        pass

    @property
    def payload(self) -> dict | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass


class HookDeliveryResponse(NonCompletableGithubObject):
    """
    This class represents a HookDeliveryResponse.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery/properties/response

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"payload": self._payload.value})

    @property
    def headers(self) -> dict | None:
        pass

    @property
    def payload(self) -> str | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass


class HookDelivery(HookDeliverySummary):
    """
    This class represents a HookDelivery.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({"id": self._id.value})

    @property
    def request(self) -> HookDeliveryRequest | None:
        pass

    @property
    def response(self) -> HookDeliveryResponse | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass
            # self._response = self._makeDictAttribute(attributes["response"])
