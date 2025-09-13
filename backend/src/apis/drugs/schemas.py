from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Annotated, Any, Dict, Generic, List, Type, TypeVar

from pydantic import Field

T = TypeVar("T", bound="BaseData")


def _to_snake_case(s: str) -> str:
    if not s:
        return s
    # Add underscore before uppercase letters, then convert to lowercase
    s = re.sub(r"(?<!^)(?=[A-Z])", "_", s).lower()
    return s.replace("-", "_")


def _process_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    return {_to_snake_case(k): v for k, v in data.items()}


@dataclass
class BaseData:
    @classmethod
    def from_dict(cls: Type[T], data: Dict[str, Any]) -> T:
        processed_data = _process_dict(data)
        class_fields = {f.name for f in cls.__dataclass_fields__.values()}
        return cls(**{k: v for k, v in processed_data.items() if k in class_fields})


# Common Response Wrappers
@dataclass
class Header(BaseData):
    result_code: Annotated[str | None, Field(description="결과 코드")] = None
    result_msg: Annotated[str | None, Field(description="결과 메시지")] = None


@dataclass
class Body(Generic[T]):
    num_of_rows: Annotated[int | None, Field(description="한 페이지 결과 수")] = None
    page_no: Annotated[int | None, Field(description="페이지 번호")] = None
    total_count: Annotated[int | None, Field(description="전체 결과 수")] = None
    items: Annotated[List[T], Field(description="항목 목록")] = field(
        default_factory=list
    )

    @classmethod
    def from_dict(
        cls: Type[Body[T]], data: Dict[str, Any], item_cls: Type[T]
    ) -> Body[T]:
        processed_data = _process_dict(data)
        items_data = processed_data.get("items", [])
        if isinstance(items_data, dict) and "item" in items_data:
            items_data = items_data["item"]
        if not isinstance(items_data, list):
            items_data = [items_data]  # Ensure it's always a list for iteration

        items = [item_cls.from_dict(item_data) for item_data in items_data]

        return cls(
            num_of_rows=processed_data.get("num_of_rows"),
            page_no=processed_data.get("page_no"),
            total_count=processed_data.get("total_count"),
            items=items,
        )


@dataclass
class ApiResponse(Generic[T]):
    header: Header
    body: Body[T]

    @classmethod
    def from_dict(
        cls: Type[ApiResponse[T]], data: Dict[str, Any], item_cls: Type[T]
    ) -> ApiResponse[T]:
        header_data = data.get("header", {})
        body_data = data.get("body", {})
        return cls(
            header=Header.from_dict(header_data),
            body=Body.from_dict(body_data, item_cls),
        )


# Schemas for Easy Drug API
@dataclass
class EasyDrugInfoItem(BaseData):
    entp_name: Annotated[str | None, Field(description="업체명")] = None
    item_name: Annotated[str | None, Field(description="품목명")] = None
    item_seq: Annotated[str | None, Field(description="품목 일련 번호")] = None
    efcy_qesitm: Annotated[str | None, Field(description="효능 효과 질문")] = None
    use_method_qesitm: Annotated[str | None, Field(description="사용 방법 질문")] = None
    atpn_warn_qesitm: Annotated[str | None, Field(description="주의 경고 질문")] = None
    atpn_qesitm: Annotated[str | None, Field(description="주의 사항 질문")] = None
    intrc_qesitm: Annotated[str | None, Field(description="상호 작용 질문")] = None
    se_qesitm: Annotated[str | None, Field(description="부작용 질문")] = None
    deposit_method_qesitm: Annotated[
        str | None, Field(description="보관 방법 질문")
    ] = None
    open_de: Annotated[str | None, Field(description="공개 일자")] = None
    update_de: Annotated[str | None, Field(description="업데이트 일자")] = None
    item_image: Annotated[str | None, Field(description="품목 이미지")] = None
