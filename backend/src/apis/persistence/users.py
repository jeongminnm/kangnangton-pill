import os
from pymongo import MongoClient
from pydantic import BaseModel

type DrugId = str  # 품목기준코드

# MongoDB connection
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client.get_database("hackathon")
users_collection = db.get_collection("users")


class Drug(BaseModel):
    drug_id: DrugId
    alert_at: str | None = None  # 24H, HH:MM 형식


class User(BaseModel):
    """
    User model for storing user information and their drug alerts.
    uid: Unique identifier for the user. Recommended to generate with `crypto.randomUUID()`.
    Save it, or you will lose the user data.
    alert isn't meant to be written by the user. It is kind of abstract property to show drugs time without decrypting(in future).
    """

    uid: str
    name: str
    drugs: list[Drug] = []  # It can be encrypted, but not implemented yet.
    alert: list[str] = []  # List of times when the user should be alerted.
    alert_token: str | None = (
        None  # Token for alerting the user, can be used for push notifications or other alert mechanisms.
    )


def create(uid: str, obj: User | None = None) -> bool:
    """
    Create a new user with the given uid and name.
    """
    if users_collection.find_one({"uid": uid}):
        return False  # User already exists
    if obj is None:
        obj = User(uid=uid, name="", drugs=[], alert=[])
    users_collection.insert_one(obj.model_dump())
    return True


def read(uid: str) -> User | None:
    """
    Read a user with the given uid.
    """
    user_data = users_collection.find_one({"uid": uid})
    if user_data:
        return User.model_validate(user_data)
    return None


def update(uid: str, obj: User) -> bool:
    """
    Update a user with the given uid.
    """
    result = users_collection.replace_one({"uid": uid}, obj.model_dump())
    return result.matched_count > 0


def delete(uid: str) -> bool:
    """
    Delete a user with the given uid.
    """
    result = users_collection.delete_one({"uid": uid})
    return result.deleted_count > 0


def user_list() -> list[str]:
    """
    List all users.
    """
    return [user["uid"] for user in users_collection.find({}, {"uid": 1, "_id": 0})]


def find_users_to_alert(time: str) -> "list[User]":
    """
    Find users who need to be alerted at the given time.
    """
    return [
        User.model_validate(user_data)
        for user_data in users_collection.find({"alert": time})
    ]


__all__ = [
    "create",
    "read",
    "update",
    "delete",
    "user_list",
    "User",
    "Drug",
    "find_users_to_alert",
]
