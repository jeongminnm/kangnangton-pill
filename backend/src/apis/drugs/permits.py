from __future__ import annotations

import os
import re

import httpx

from src import schema

from .image import get_image_from_drug


def clean_text(text: str) -> str:
    # Convert <ARTICLE title="..."> HTML tags to Markdown bold syntax
    text = re.sub(r'<ARTICLE title="([^"]+?)(\s/)?">', r"**\1**\n", text)
    # remove CDATA
    text = re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", text, flags=re.DOTALL)
    # remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)
    # remove nbsp
    text = re.sub(r"&nbsp;", " ", text)
    # remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()
    # remove newlines
    text = re.sub(r"\n+", " ", text)
    # remove leading and trailing spaces
    text = text.strip()
    return text


async def get_detail_drug_info(id: str) -> schema.DrugDetail | None:
    endpoint = "http://apis.data.go.kr/1471000/DrugPrdtPrmsnInfoService06/getDrugPrdtPrmsnDtlInq05"
    params = {
        "serviceKey": os.getenv("DATAPORTAL_API_KEY"),
        "pageNo": 1,
        "numOfRows": 1,
        "type": "json",
        "item_seq": id,
    }
    async with httpx.AsyncClient(verify=False) as client:
        response = await client.get(
            endpoint,
            params=params,
        )
        if "items" not in response.json()["body"]:
            return None
        data = response.json()["body"]["items"][0]
        img = await get_image_from_drug(id=data["ITEM_SEQ"])
        return schema.DrugDetail(
            id=data["ITEM_SEQ"],
            name=data["ITEM_NAME"],
            image=img[0].image if img else None,
            description_effect=clean_text(data.get("EE_DOC_DATA", "")),
            description_notice=clean_text(data.get("NB_DOC_DATA", "")),
            description_usage=clean_text(data.get("UD_DOC_DATA", "")),
        )  # type: ignore
