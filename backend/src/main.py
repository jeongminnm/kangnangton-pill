from datetime import datetime
from typing import List

import fastapi
import google.genai.types as gemini_types
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import src.userroute as userroute
from src import schema
from src.apis import drugs, gemini
from src.apis.alert import send_notification
from src.apis.persistence import users

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["Authorization", "*"],
)
notfound = fastapi.Response(
    status_code=fastapi.status.HTTP_404_NOT_FOUND,
    content="[]",
    media_type="application/json",
)


@app.post("/prescriptionToDrugs", response_model=schema.OCRPrescriptionSchema)
async def prescription_to_drugs(
    file: fastapi.UploadFile = fastapi.File(
        ..., description="Prescription image file in JPEG format"
    )
):
    """
    Convert prescription image to drug information.
    This endpoint accepts an image of a prescription and returns the drug information.
    """
    res = await gemini(
        [
            "Let's convert the prescription image to drug information. Make sure to extract the medicine name, dosage, how to take it, and any other relevant details.",
            await file.read(),
        ],
        schema=schema.OCRPrescriptionSchema,
        safety_thresold=gemini_types.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
    )
    return res.parsed


@app.get(
    "/searchDrugs",
    response_model=List[schema.DrugSearch],
)
async def search_drugs(
    id: str = fastapi.Query(None, description="Unique identifier for the drug."),
    name: str = fastapi.Query(None, description="Name of the drug to search for."),
    amount: int = fastapi.Query(1, description="Amount of the drug to search for."),
):
    """
    Search for drugs by name.
    This endpoint allows users to search for drugs by their name.
    Either `id` or `name` must be provided, and `amount` is optional.
    """
    client = drugs.EasyDrugClient()
    response = await client.get_edrug_list(
        item_name=name, num_of_rows=amount, item_seq=id
    )
    if response is not None and len(response.body.items) > 0:
        return [
            schema.DrugSearch(
                id=i.item_seq,  # type: ignore
                name=i.item_name,  # type: ignore
                image=i.item_image,
            )
            for i in response.body.items
        ]
    response = await drugs.get_image_from_drug(id=id, name=name, amount=amount)
    print(response)
    return response if response is not None else []


@app.post(
    "/drugInformation",
    response_model=schema.DrugDetail,
)
async def get_drug_information(
    id: str = fastapi.Query(
        ..., description="Id of the drug to get information for. Example: 201007672"
    )
):
    """
    Get detailed information about a specific drug.
    This endpoint retrieves detailed information about a drug by its name.
    """
    response = await drugs.get_detail_drug_info(id=id)
    if response is not None:
        return response

    return notfound


app.include_router(userroute.router, prefix="/api", tags=["User Management"])


@app.get(
    "/cron",
    description="Check drug alerts and send notifications if needed. It should be run periodically.",
)
async def check_drug_alerts():
    print("Checking drug alerts...")
    time = datetime.now().strftime("%H:%M")
    user_alert_required = users.find_users_to_alert(time)

    print(f"Users to alert: {len(user_alert_required)}")
    for user in user_alert_required:
        if user.alert_token is None:
            print(f"User {user.uid} has no alert token, skipping notification.")
            continue
        try:
            print(f"Sending notification to {user.name} at {time}")
            send_notification(
                user.alert_token,
                "약 복용 알림",
                "지금 약을 복용할 시간입니다. 약을 복용하세요.",
            )
        except Exception as e:
            print(f"Failed to send notification to {user.name}: {e}")


from src import compatible

app.include_router(compatible.router, prefix="/compatible", tags=["Compatible API"])
