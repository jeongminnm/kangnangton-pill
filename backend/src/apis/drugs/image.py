import os

import httpx

from src import schema
import json


async def get_image_from_drug(
    id: str | None = None, name: str | None = None, amount: int = 1
) -> list[schema.DrugSearch] | None:
    endpoint = "http://apis.data.go.kr/1471000/MdcinGrnIdntfcInfoService02/getMdcinGrnIdntfcInfoList02"
    params = {
        "serviceKey": os.getenv("DATAPORTAL_API_KEY"),
        "numOfRows": amount,
        "item_seq": id,
        "item_name": name,
        "type": "json",
    }
    # remove None values from params
    params = {k: v for k, v in params.items() if v is not None}
    if not ("item_seq" in params or "item_name" in params):
        raise ValueError("Either item_seq or item_name must be provided.")

    async with httpx.AsyncClient() as client:
        response = await client.get(endpoint, params=params)
        print(response.text)
        if "json" in response.headers.get("Content-Type"):
            return [
                schema.DrugSearch(
                    id=data["ITEM_SEQ"],
                    name=data["ITEM_NAME"],
                    image=data.get("ITEM_IMAGE", None),
                )
                for data in json.loads(response.text)["body"]["items"]
            ]

        return None  # Who the fuck made HTTP 200 as error
