from fastapi import APIRouter

router = APIRouter()

@router.post("/auth/register")
def post_auth_register():
    return 0

@router.post("/auth/login")
def post_subjects():
    return 0