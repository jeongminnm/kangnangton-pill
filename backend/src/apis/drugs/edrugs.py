from __future__ import annotations

import os
from typing import Any

import httpx
from dotenv import load_dotenv

from .schemas import ApiResponse, EasyDrugInfoItem


class EasyDrugClient:
    """
    Client for DrbEasyDrugInfoService (e약은요).
    """

    BASE_URL = "http://apis.data.go.kr/1471000/DrbEasyDrugInfoService"

    def __init__(self) -> None:
        load_dotenv()
        self.service_key = os.environ["DATAPORTAL_API_KEY"]

    async def _request(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
    ) -> ApiResponse[EasyDrugInfoItem] | None:
        if params is None:
            params = {}

        # Filter out None values and convert all params to string
        params = {k: str(v) for k, v in params.items() if v is not None}

        all_params = {
            "serviceKey": self.service_key,
            "type": "json",
            **params,
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/{endpoint}",
                    params=all_params,
                )
                response.raise_for_status()

                if not response.text:
                    print(f"Empty response from {response.request.url!r}")
                    return None
                data = response.json()
                if not data or ("body" not in data):
                    return None
                return ApiResponse.from_dict(data, EasyDrugInfoItem)
        except httpx.RequestError as e:
            print(f"Error fetching data from {e.request.url!r}: {e}")
            return None
        except (KeyError, TypeError, ValueError) as e:
            print(f"Error parsing response: {e}")
            return None

    async def get_edrug_list(
        self,
        page_no: int | None = None,
        num_of_rows: int | None = None,
        entp_name: str | None = None,
        item_name: str | None = None,
        item_seq: str | None = None,
        efficacy_question: str | None = None,
        usage_method_question: str | None = None,
        caution_warning_question: str | None = None,
        caution_question: str | None = None,
        interaction_question: str | None = None,
        side_effect_question: str | None = None,
        storage_method_question: str | None = None,
        open_date: str | None = None,
        update_date: str | None = None,
    ) -> ApiResponse[EasyDrugInfoItem] | None:
        """
        e약은요 정보 조회

        Args:
            page_no (int | None): 페이지 번호
            num_of_rows (int | None): 한 페이지 결과 수
            entp_name (str | None): 업체명
            item_name (str | None): 제품명
            item_seq (str | None): 품목기준코드
            efficacy_question (str | None): 이 약의 효능은 무엇입니까?
            usage_method_question (str | None): 이 약은 어떻게 사용합니까?
            caution_warning_question (str | None): 이 약을 사용하기 전에 반드시 알아야 할 내용은 무엇입니까?
            caution_question (str | None): 이 약의 사용상 주의사항은 무엇입니까?
            interaction_question (str | None): 이 약을 사용하는 동안 주의해야 할 약 또는 음식은 무엇입니까?
            side_effect_question (str | None): 이 약은 어떤 이상반응이 나타날 수 있습니까?
            storage_method_question (str | None): 이 약은 어떻게 보관해야 합니까?
            open_date (str | None): 공개일자
            update_date (str | None): 수정일자
        """
        params = {
            "pageNo": page_no,
            "numOfRows": num_of_rows,
            "entpName": entp_name,
            "itemName": item_name,
            "itemSeq": item_seq,
            "efcyQesitm": efficacy_question,
            "useMethodQesitm": usage_method_question,
            "atpnWarnQesitm": caution_warning_question,
            "atpnQesitm": caution_question,
            "intrcQesitm": interaction_question,
            "seQesitm": side_effect_question,
            "depositMethodQesitm": storage_method_question,
            "openDe": open_date,
            "updateDe": update_date,
        }
        return await self._request("getDrbEasyDrugList", params)
