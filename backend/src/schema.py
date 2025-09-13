import enum

from pydantic import BaseModel


class OCRPrescriptionSchema(BaseModel):
    """
    Schema for the OCR prescription response.
    Attributes:
        drugs: A list of DrugInferenced objects representing the drugs in the prescription.
    """

    drugs: "list[DrugInferenced]"

    class DrugInferenced(BaseModel):
        """
        Representing a drug item with its details.
        Attributes:
            name: The name of the medicine.
            dose_per_day: The number of doses per day.
            amount_per_dose: The amount of drug per dose.
            total_day: The total number of days for the prescription.
        """

        name: str
        dose_per_day: int
        amount_per_dose: float
        total_day: int


class Drug(BaseModel):
    """
    Represents detailed information about a drug.
    Attributes:
        id: Unique identifier for the drug.
        name: Name of the drug.
        image: Optional image URL of the drug.
        alarm: List of times for medication reminders. Format is a string in HH:MM format. This is local time(KST).
    """

    id: str
    name: str
    image: str | None
    alarm: "list[str]"


class DrugSearch(BaseModel):
    """
    Represents a drug search result.
    Attributes:
        id: Unique identifier for the drug.
        name: Name of the drug.
        image: Optional image URL of the drug.
    """

    id: str
    name: str
    image: str | None


class DrugDetail(BaseModel):
    """
    Represents detailed information about a drug.
    Attributes:
        id: Unique identifier for the drug.
        name: Name of the drug.
        image: Optional image URL of the drug.
        description_*: Description of the drug, used only when necessary due to size constraints.
        alarm: List of times for medication reminders. Format is a string in HH:MM format. This is local time(KST).
    """

    id: str
    name: str
    image: str | None
    description_usage: str
    description_effect: str
    description_notice: str
