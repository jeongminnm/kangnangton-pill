import fastapi
from fastapi import APIRouter

from src.apis.persistence import users

router = APIRouter()


@router.post("/users/create", status_code=fastapi.status.HTTP_201_CREATED)
async def create_user(uid: str, name: str = "사용자"):
    """
    Create a new user with the given uid and name.
    """
    if users.create(uid, users.User(uid=uid, name=name)):
        return {"message": "User created successfully."}
    return fastapi.Response(
        {"message": "User already exists."},
        status_code=fastapi.status.HTTP_409_CONFLICT,
    )


@router.get("/users/{uid}", response_model=users.User)
async def get_user(uid: str):
    """
    Get user information by uid.
    """
    user = users.read(uid)
    if user is None:
        return fastapi.Response(
            {"message": "User not found."},
            status_code=fastapi.status.HTTP_404_NOT_FOUND,
        )
    return user


@router.put("/users/{uid}", response_model=users.User)
async def update_user(uid: str, user: users.User):
    """
    Update user information by uid. It replaces the entire user object.
    """
    if user.uid != uid:
        return fastapi.Response(
            {
                "message": "User ID mismatch. Ensure the uid in the path matches the uid in the body."
            },
            status_code=fastapi.status.HTTP_400_BAD_REQUEST,
        )
    user.alert = [i.alert_at for i in user.drugs if i.alert_at is not None]

    if users.update(uid, user):
        return user
    return fastapi.Response(
        {"message": "User not found."},
        status_code=fastapi.status.HTTP_404_NOT_FOUND,
    )


@router.delete("/users/{uid}", status_code=fastapi.status.HTTP_204_NO_CONTENT)
async def delete_user(uid: str):
    """
    Delete user by uid. It means the account will be closed and all data will be removed. Confirmation is required.
    """
    if users.delete(uid):
        return None
    return fastapi.Response(
        {"message": "User not found."},
        status_code=fastapi.status.HTTP_404_NOT_FOUND,
    )
