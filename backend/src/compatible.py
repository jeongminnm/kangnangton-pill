import fastapi
from fastapi.routing import APIRouter
from pydantic import BaseModel

router = APIRouter()


class DrugCompatible(BaseModel):
    """
    `link`: URL to the detailed information of the drug, provided from 의약품안전나라.
    """

    name: str
    imageUrl: str | None
    usage: str
    caution: str
    link: str
    id: str


@router.get("/search", response_model=list[DrugCompatible])
async def search_drug_compatible(
    name: str = fastapi.Query(..., description="Name of the drug to search for."),
    amount: int = fastapi.Query(
        1,
        description="Amount of the drug to search for. Not planning to support pagination yet. Use this.",
    ),
) -> list[DrugCompatible]:
    """
    Search for compatible drugs by name.
    This endpoint allows users to search for compatible drugs by their name.
    """
    from src.apis.drugs import permits

    query = await permits.get_image_from_drug(name=name, amount=amount)
    assert query is not None, "Query should not be None"
    detailed = [await permits.get_detail_drug_info(id=i.id) for i in query]
    return [
        DrugCompatible(
            name=i.id,
            imageUrl=i.image,
            usage=i.description_usage,
            caution=i.description_notice,
            link=f"https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq={i.id}",
            id=i.id,
        )
        for i in detailed
        if i is not None
    ]
